from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.responses import FileResponse, HTMLResponse
from schemas import BuildRequest, BuildResponse
from services.builder_service import BuilderService
from repository.db import get_conn
from auth import get_current_user

router = APIRouter(tags=["Builds"])
service = BuilderService()


@router.post("/builds", response_model=BuildResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
async def generate_build(request: BuildRequest):
    try:
        return await service.generate_site(request)
    except PermissionError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/builds/{build_id}", response_class=HTMLResponse)
def preview_build(build_id: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT html FROM builds WHERE build_id = %s", (build_id,))
            row = cur.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="El build no existe o ya fue eliminado")
    return HTMLResponse(row["html"])


@router.get("/builds/{build_id}/archive", dependencies=[Depends(get_current_user)])
def download_archive(build_id: str):
    try:
        zip_path = service.get_archive_path(build_id)
        return FileResponse(zip_path, media_type="application/zip", filename=f"{build_id}.zip")
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
