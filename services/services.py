from repository.repositories import BlogRepository, PostRepository, LandingRepository
from schemas import PostStatus

class BlogService:
    def __init__(self): self.repo = BlogRepository()
    def list_all(self):
        return self.repo.get_all()
    def create(self, data):
        if self.repo.get_by_name(data.name): raise ValueError("Ya existe un blog con ese name")
        return self.repo.save(data)
    def get(self, blog_id: int):
        blog = self.repo.get_by_id(blog_id)
        if not blog: raise KeyError("El blog no existe")
        return blog
    def update(self, blog_id: int, data):
        if not self.repo.get_by_id(blog_id): raise KeyError("El blog no existe")
        existing = self.repo.get_by_name(data.name)
        if existing and existing["blog_id"] != blog_id: raise ValueError("El nuevo name ya lo usa otro blog")
        return self.repo.update(blog_id, data)

class PostService:
    def __init__(self): self.repo = PostRepository()
    def create(self, blog_id: int, data):
        if self.repo.get_by_blog_and_slug(blog_id, data.slug): raise ValueError("El slug ya existe en ese blog")
        return self.repo.save(blog_id, data)
    def list_posts(self, blog_id: int, status, limit: int, offset: int):
        posts = self.repo.get_by_blog(blog_id)
        if status: posts = [p for p in posts if p["status"] == status]
        return {"items": posts[offset: offset + limit], "total": len(posts)}
    def get(self, post_id: int):
        post = self.repo.get_by_id(post_id)
        if not post: raise KeyError("El post no existe")
        return post
    def update(self, post_id: int, data):
        post = self.get(post_id)
        existing = self.repo.get_by_blog_and_slug(post["blog_id"], data.slug)
        if existing and existing["post_id"] != post_id: raise ValueError("El nuevo slug ya existe en ese blog")
        return self.repo.update(post_id, {"title": data.title, "slug": data.slug, "content": data.content, "tags": getattr(data, "tags", []) or []})
    def change_status(self, post_id: int, new_status: PostStatus):
        post = self.get(post_id)
        if post["status"] == new_status: raise ValueError(f"El post ya está en estado {new_status}")
        return self.repo.update(post_id, {"status": new_status})
    def delete(self, post_id: int):
        self.get(post_id)
        self.repo.delete(post_id)

class LandingService:
    def __init__(self): self.repo = LandingRepository()
    def get(self):
        landing = self.repo.get()
        if not landing: raise KeyError("La landing todavía no se ha creado")
        return landing
    def save(self, data):
        orders = [s.order for s in data.sections]
        if len(orders) != len(set(orders)): raise ValueError("Hay dos secciones con el mismo order")
        return self.repo.save(data)
