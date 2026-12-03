from fastapi import APIRouter, HTTPException
from schemas import MetricsResponse
from typing import Optional
from datetime import date

router = APIRouter(tags=["Metrics"])

@router.get("/blogs/{blog_id}/metrics", response_model=MetricsResponse)
def get_metrics(blog_id: int, date_from: Optional[date] = None, date_to: Optional[date] = None):
    if date_from and date_to and date_from > date_to:
        raise HTTPException(status_code=422, detail="date_from es posterior a date_to")
    return {"blog_id": blog_id, "views_total": 14520, "unique_visitors": 9830}
