from datetime import datetime, timezone
import uuid
from repository.db import get_conn

VISIT_COLUMNS = "visit_id, blog_id, page_path, visitor_id, visited_at"


class VisitRepository:
    def save(self, data):
        visit_id = uuid.uuid4().hex[:24]
        visited_at = datetime.now(timezone.utc)
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"INSERT INTO visits({VISIT_COLUMNS}) VALUES(%s, %s, %s, %s, %s) RETURNING {VISIT_COLUMNS}",
                    (visit_id, data.blog_id, data.page_path, data.visitor_id, visited_at),
                )
                return cur.fetchone()

    def get_by_blog_and_date(self, blog_id: int, desde=None, hasta=None):
        sql = f"SELECT {VISIT_COLUMNS} FROM visits WHERE blog_id = %s"
        params = [blog_id]
        if desde:
            sql += " AND visited_at::date >= %s"
            params.append(desde)
        if hasta:
            sql += " AND visited_at::date <= %s"
            params.append(hasta)
        sql += " ORDER BY visited_at"
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                return [dict(row) for row in cur.fetchall()]
