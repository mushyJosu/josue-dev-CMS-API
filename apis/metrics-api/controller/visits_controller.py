from fastapi import APIRouter, status
from schemas import VisitCreate, VisitResponse
from services.metrics_service import MetricsService

router = APIRouter(tags=["Visits"])
service = MetricsService()

# Paso 5: Endpoint REST para registrar la visita desde el sitio publicado
@router.post("/visits", response_model=VisitResponse, status_code=status.HTTP_201_CREATED)
def register_visit(visit: VisitCreate):
    # Los errores 422 de formato los maneja automáticamente Pydantic mediante VisitCreate
    result = service.register_visit(visit)
    return {"visit_id": result["visit_id"], "visited_at": result["visited_at"]}
