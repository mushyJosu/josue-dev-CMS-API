import strawberry
from typing import Optional
from datetime import date
from services.metrics_service import MetricsService

@strawberry.type
class Metricas:
    blogId: int
    visitas: int
    visitantesUnicos: int

@strawberry.type
class Query:
    @strawberry.field
    def metricas(self, blogId: int, desde: Optional[date] = None, hasta: Optional[date] = None) -> Metricas:
        if blogId < 1:
            raise ValueError("blogId debe ser mayor o igual a 1")
        if desde and hasta and desde > hasta:
            raise ValueError("La fecha 'desde' no puede ser posterior a 'hasta'")
            
        service = MetricsService()
        stats = service.get_metrics(blogId, desde, hasta)
        
        return Metricas(
            blogId=blogId,
            visitas=stats["visitas"],
            visitantesUnicos=stats["visitantesUnicos"]
        )

schema = strawberry.Schema(query=Query)
