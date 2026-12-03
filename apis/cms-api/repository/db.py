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
                CREATE TABLE IF NOT EXISTS blogs (
                    blog_id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE,
                    description TEXT,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS posts (
                    post_id SERIAL PRIMARY KEY,
                    blog_id INTEGER NOT NULL REFERENCES blogs(blog_id),
                    title TEXT NOT NULL,
                    slug TEXT NOT NULL,
                    content TEXT NOT NULL,
                    tags TEXT[] NOT NULL DEFAULT '{}',
                    status TEXT NOT NULL DEFAULT 'BORRADOR',
                    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                    UNIQUE (blog_id, slug)
                )
            """)
            cur.execute("CREATE INDEX IF NOT EXISTS idx_posts_blog_status ON posts(blog_id, status)")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS landing (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    headline TEXT NOT NULL,
                    summary TEXT,
                    intro_md TEXT,
                    show_recent_posts BOOLEAN NOT NULL DEFAULT TRUE,
                    recent_posts_limit INTEGER NOT NULL DEFAULT 5,
                    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS landing_sections (
                    id SERIAL PRIMARY KEY,
                    landing_id INTEGER NOT NULL REFERENCES landing(id),
                    title TEXT NOT NULL DEFAULT '',
                    content TEXT NOT NULL DEFAULT '',
                    ord INTEGER NOT NULL,
                    enabled BOOLEAN NOT NULL DEFAULT TRUE,
                    UNIQUE (landing_id, ord)
                )
            """)
