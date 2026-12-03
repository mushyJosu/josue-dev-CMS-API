from repository.repositories import VisitRepository

class MetricsService:
    def __init__(self):
        self.repo = VisitRepository()
        
    def register_visit(self, data):
        return self.repo.save(data)
        
    def get_metrics(self, blog_id: int, desde=None, hasta=None):
        # Paso 3: Las invariantes indican que si un blog no tiene visitas, devuelve 0 y 0 (no error).
        visits = self.repo.get_by_blog_and_date(blog_id, desde, hasta)
        
        visitas_totales = len(visits)
        # visitantesUnicos es el número de visitor_id distintos (garantizando que nunca será mayor que visitas)
        visitantes_unicos = len(set(v["visitor_id"] for v in visits))
        
        return {
            "visitas": visitas_totales,
            "visitantesUnicos": visitantes_unicos
        }
