from repository.db import blogs_db, posts_db, landing_db
from datetime import datetime, timezone

DEFAULT_LANDING = {
    "headline": "Hola, soy Josue",
    "summary": "Desarrollador y creador. Bienvenido a mi portafolio y blog personal.",
    "intro_md": "Me gusta construir y contarlo. Aquí comparto aprendizajes, experimentos y lecciones de proyectos reales.\n\nCuando quieres pasar de la idea a algo funcional, pongo esa experiencia a tu favor.",
    "show_recent_posts": True,
    "recent_posts_limit": 5,
    "sections": [],
}

def normalize_landing(data: dict | None):
    base = {**DEFAULT_LANDING}
    if not data:
        return {**base, "updated_at": datetime.now(timezone.utc)}
    base.update({k: v for k, v in data.items() if k != "sections"})
    sections = data.get("sections") or base["sections"]
    norm_sections = []
    for i, s in enumerate(sections):
        if hasattr(s, "model_dump"): s = s.model_dump()
        norm_sections.append({
            "title": str(s.get("title", "") or ""),
            "content": str(s.get("content", "") or ""),
            "order": int(s.get("order", i + 1) or i + 1),
            "enabled": bool(s.get("enabled", True)),
        })
    base["sections"] = norm_sections
    base["updated_at"] = data.get("updated_at") or datetime.now(timezone.utc)
    return base

class BlogRepository:
    def get_all(self): return list(blogs_db.values())
    def get_by_id(self, blog_id: int): return blogs_db.get(blog_id)
    def get_by_name(self, name: str):
        return next((b for b in blogs_db.values() if b["name"] == name), None)
    def save(self, blog_data):
        new_id = len(blogs_db) + 1
        new_blog = {"blog_id": new_id, "name": blog_data.name, "description": blog_data.description, "created_at": datetime.now(timezone.utc)}
        blogs_db[new_id] = new_blog
        return new_blog
    def update(self, blog_id: int, blog_data):
        blogs_db[blog_id].update({"name": blog_data.name, "description": blog_data.description})
        return blogs_db[blog_id]

class PostRepository:
    def get_by_id(self, post_id: int): return posts_db.get(post_id)
    def get_by_blog_and_slug(self, blog_id: int, slug: str):
        return next((p for p in posts_db.values() if p["blog_id"] == blog_id and p["slug"] == slug), None)
    def get_by_blog(self, blog_id: int):
        return [p for p in posts_db.values() if p["blog_id"] == blog_id]
    def save(self, blog_id: int, post_data):
        new_id = len(posts_db) + 1
        now = datetime.now(timezone.utc)
        new_post = {"post_id": new_id, "blog_id": blog_id, "title": post_data.title, "slug": post_data.slug,
                    "content": post_data.content, "tags": getattr(post_data, "tags", []) or [], "status": "BORRADOR", "created_at": now, "updated_at": now}
        posts_db[new_id] = new_post
        return new_post
    def update(self, post_id: int, update_data):
        posts_db[post_id].update(update_data)
        posts_db[post_id]["updated_at"] = datetime.now(timezone.utc)
        return posts_db[post_id]
    def delete(self, post_id: int):
        if post_id in posts_db: del posts_db[post_id]

class LandingRepository:
    def get(self):
        data = landing_db.get("singleton")
        return normalize_landing(data) if data else None
    def save(self, landing_data):
        payload = landing_data.model_dump() if hasattr(landing_data, "model_dump") else dict(landing_data)
        payload["updated_at"] = datetime.now(timezone.utc)
        landing_db["singleton"] = normalize_landing(payload)
        return landing_db["singleton"]
