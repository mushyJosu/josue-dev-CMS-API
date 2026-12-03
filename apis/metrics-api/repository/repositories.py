from repository.db import visits_collection
from datetime import datetime, timezone
import uuid

class VisitRepository:
    def save(self, data):
        # Simula un ObjectId de MongoDB (24 caracteres hexadecimales)
        visit_id = uuid.uuid4().hex[:24]
        visited_at = datetime.now(timezone.utc)
        
        new_visit = {
            "visit_id": visit_id,
            "blog_id": data.blog_id,
            "page_path": data.page_path,
            "visitor_id": data.visitor_id,
            "visited_at": visited_at
        }
        visits_collection.append(new_visit)
        return new_visit

    def get_by_blog_and_date(self, blog_id: int, desde=None, hasta=None):
        results = [v for v in visits_collection if v["blog_id"] == blog_id]
        
        if desde:
            results = [v for v in results if v["visited_at"].date() >= desde]
        if hasta:
            results = [v for v in results if v["visited_at"].date() <= hasta]
            
        return results
