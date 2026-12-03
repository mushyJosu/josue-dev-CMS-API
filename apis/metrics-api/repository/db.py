import os
import psycopg
from psycopg.rows import dict_row

def get_conn():
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("Configura DATABASE_URL con la cadena de Supabase.")
    return psycopg.connect(url, row_factory=dict_row)


def init_schema():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS visits (
                    visit_id TEXT PRIMARY KEY,
                    blog_id INTEGER NOT NULL,
                    page_path TEXT NOT NULL,
                    visitor_id TEXT NOT NULL,
                    visited_at TIMESTAMPTZ NOT NULL DEFAULT now()
                )
            """)
            cur.execute("CREATE INDEX IF NOT EXISTS idx_visits_blog_date ON visits(blog_id, visited_at)")
