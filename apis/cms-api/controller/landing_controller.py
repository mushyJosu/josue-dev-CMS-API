from fastapi import APIRouter, HTTPException, Depends
from schemas import LandingCreate, LandingResponse
from services.services import LandingService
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
def save_landing(landing: LandingCreate):
    try:
        return service.save(landing)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
