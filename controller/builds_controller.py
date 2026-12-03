from fastapi import APIRouter, HTTPException, status, Depends
from schemas import BuildRequest, BuildResponse
from services.builder_service import BuilderService
from fastapi.responses import FileResponse
from auth import get_current_user

router = APIRouter(tags=["Builds"])
service = BuilderService()

@router.post("/builds", response_model=BuildResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
async def generate_build(request: BuildRequest):
    try:
        result = await service.generate_site(request)
        return result
    except PermissionError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/builds/{build_id}/archive", dependencies=[Depends(get_current_user)])
def download_archive(build_id: str):
    try:
        zip_path = service.get_archive_path(build_id)
        return FileResponse(zip_path, media_type="application/zip", filename=f"{build_id}.zip")
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
