from datetime import datetime, timezone
from repository.db import get_conn

DEFAULT_LANDING = {
    "headline": "Hola, soy Josue",
    "summary": "Desarrollador y creador. Bienvenido a mi portafolio y blog personal.",
    "intro_md": "Me gusta construir y contarlo. Aquí comparto aprendizajes, experimentos y lecciones de proyectos reales.\n\nCuando quieres pasar de la idea a algo funcional, pongo esa experiencia a tu favor.",
    "show_recent_posts": True,
    "recent_posts_limit": 5,
    "sections": [],
}

BLOG_COLUMNS = "blog_id, name, description, created_at"
POST_COLUMNS = "post_id, blog_id, title, slug, content, tags, status, created_at, updated_at"


def normalize_landing(data: dict | None):
    base = {**DEFAULT_LANDING}
    if not data:
        return {**base, "updated_at": datetime.now(timezone.utc)}
    base.update({k: v for k, v in data.items() if k != "sections"})
    norm_sections = []
    for i, s in enumerate(data.get("sections") or []):
        if hasattr(s, "model_dump"):
            s = s.model_dump()
        norm_sections.append({
            "title": str(s.get("title", "") or ""),
            "content": str(s.get("content", "") or ""),
            "order": int(s.get("order", i + 1) or i + 1),
            "enabled": bool(s.get("enabled", True)),
        })
    base["sections"] = norm_sections
    base["updated_at"] = data.get("updated_at") or datetime.now(timezone.utc)
    return base


def _status(value):
    return getattr(value, "value", value)


class BlogRepository:
    def get_all(self):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(f"SELECT {BLOG_COLUMNS} FROM blogs ORDER BY blog_id")
                return [dict(row) for row in cur.fetchall()]

    def get_by_id(self, blog_id: int):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(f"SELECT {BLOG_COLUMNS} FROM blogs WHERE blog_id = %s", (blog_id,))
                return cur.fetchone()

    def get_by_name(self, name: str):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(f"SELECT {BLOG_COLUMNS} FROM blogs WHERE name = %s", (name,))
                return cur.fetchone()

    def save(self, blog_data):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"INSERT INTO blogs(name, description, created_at) VALUES(%s, %s, %s) RETURNING {BLOG_COLUMNS}",
                    (blog_data.name, blog_data.description, datetime.now(timezone.utc)),
                )
                return cur.fetchone()

    def update(self, blog_id: int, blog_data):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"UPDATE blogs SET name = %s, description = %s WHERE blog_id = %s RETURNING {BLOG_COLUMNS}",
                    (blog_data.name, blog_data.description, blog_id),
                )
                return cur.fetchone()


class PostRepository:
    def get_by_id(self, post_id: int):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(f"SELECT {POST_COLUMNS} FROM posts WHERE post_id = %s", (post_id,))
                return cur.fetchone()

    def get_by_blog_and_slug(self, blog_id: int, slug: str):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(f"SELECT {POST_COLUMNS} FROM posts WHERE blog_id = %s AND slug = %s", (blog_id, slug))
                return cur.fetchone()

    def get_by_blog(self, blog_id: int):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(f"SELECT {POST_COLUMNS} FROM posts WHERE blog_id = %s ORDER BY post_id", (blog_id,))
                return [dict(row) for row in cur.fetchall()]

    def save(self, blog_id: int, post_data):
        now = datetime.now(timezone.utc)
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"INSERT INTO posts(blog_id, title, slug, content, tags, status, created_at, updated_at) "
                    f"VALUES(%s, %s, %s, %s, %s, 'BORRADOR', %s, %s) RETURNING {POST_COLUMNS}",
                    (blog_id, post_data.title, post_data.slug, post_data.content,
                     getattr(post_data, "tags", []) or [], now, now),
                )
                return cur.fetchone()

    def update(self, post_id: int, update_data):
        fields = {k: v for k, v in update_data.items() if k in {"title", "slug", "content", "tags", "status"}}
        if "status" in fields:
            fields["status"] = _status(fields["status"])
        fields["updated_at"] = datetime.now(timezone.utc)
        assignments = ", ".join(f"{column} = %s" for column in fields)
        values = list(fields.values()) + [post_id]
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"UPDATE posts SET {assignments} WHERE post_id = %s RETURNING {POST_COLUMNS}",
                    values,
                )
                return cur.fetchone()

    def delete(self, post_id: int):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM posts WHERE post_id = %s", (post_id,))


class LandingRepository:
    def get(self):
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT headline, summary, intro_md, show_recent_posts, recent_posts_limit, updated_at "
                    "FROM landing WHERE id = 1"
                )
                row = cur.fetchone()
                if not row:
                    return None
                cur.execute(
                    "SELECT title, content, ord AS \"order\", enabled FROM landing_sections "
                    "WHERE landing_id = 1 ORDER BY ord"
                )
                row["sections"] = [dict(section) for section in cur.fetchall()]
                return normalize_landing(dict(row))

    def save(self, landing_data):
        payload = landing_data.model_dump() if hasattr(landing_data, "model_dump") else dict(landing_data)
        now = datetime.now(timezone.utc)
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO landing(id, headline, summary, intro_md, show_recent_posts, recent_posts_limit, updated_at) "
                    "VALUES(1, %s, %s, %s, %s, %s, %s) "
                    "ON CONFLICT (id) DO UPDATE SET headline = EXCLUDED.headline, summary = EXCLUDED.summary, "
                    "intro_md = EXCLUDED.intro_md, show_recent_posts = EXCLUDED.show_recent_posts, "
                    "recent_posts_limit = EXCLUDED.recent_posts_limit, updated_at = EXCLUDED.updated_at",
                    (payload["headline"], payload.get("summary"), payload.get("intro_md"),
                     payload.get("show_recent_posts", True), payload.get("recent_posts_limit", 5), now),
                )
                cur.execute("DELETE FROM landing_sections WHERE landing_id = 1")
                for section in payload.get("sections") or []:
                    if hasattr(section, "model_dump"):
                        section = section.model_dump()
                    cur.execute(
                        "INSERT INTO landing_sections(landing_id, title, content, ord, enabled) VALUES(1, %s, %s, %s, %s)",
                        (section.get("title", ""), section.get("content", ""),
                         section.get("order", 1), section.get("enabled", True)),
                    )
        return self.get()
