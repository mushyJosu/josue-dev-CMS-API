from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from schemas import LandingCreate, LandingResponse
from services.services import LandingService
from services.rebuild_notifier import notify_content_change
from auth import get_current_user

router = APIRouter(tags=["Landing"])
service = LandingService()


@router.get("/landing", response_model=LandingResponse)
def get_landing():
    try:
        return service.get()
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/landing", response_model=LandingResponse, dependencies=[Depends(get_current_user)])
def save_landing(landing: LandingCreate, background_tasks: BackgroundTasks):
    try:
        saved = service.save(landing)
        background_tasks.add_task(notify_content_change, "landing-updated", 1)
        return saved
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
