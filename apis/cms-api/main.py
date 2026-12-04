import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controller import blogs_controller, posts_controller, landing_controller, build_controller, metrics_controller, auth_controller, rebuild_controller
from repository.db import get_conn, init_schema
from repository.repositories import DEFAULT_LANDING
from datetime import datetime, timezone

app = FastAPI(title="API del CMS (cms-api)", version="1.0.0")

origins = [o.strip() for o in os.getenv("CORS_ORIGINS", "https://mushyjosu.github.io").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_controller.router, prefix="/api/v1")
app.include_router(blogs_controller.router, prefix="/api/v1")
app.include_router(posts_controller.router, prefix="/api/v1")
app.include_router(landing_controller.router, prefix="/api/v1")
app.include_router(build_controller.router, prefix="/api/v1")
app.include_router(metrics_controller.router, prefix="/api/v1")
app.include_router(rebuild_controller.router, prefix="/api/v1")


def seed_data():
    now = datetime.now(timezone.utc)
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO blogs(blog_id, name, description, created_at) VALUES(1, %s, %s, %s) "
                "ON CONFLICT (blog_id) DO NOTHING",
                ("Josue Dev", "Portafolio y blog personal de desarrollo de Josue.", now),
            )
            cur.execute(
                "INSERT INTO landing(id, headline, summary, intro_md, show_recent_posts, recent_posts_limit, updated_at) "
                "VALUES(1, %s, %s, %s, %s, %s, %s) ON CONFLICT (id) DO NOTHING",
                (DEFAULT_LANDING["headline"], DEFAULT_LANDING["summary"], DEFAULT_LANDING["intro_md"],
                 DEFAULT_LANDING["show_recent_posts"], DEFAULT_LANDING["recent_posts_limit"], now),
            )
            cur.execute(
                "INSERT INTO posts(post_id, blog_id, title, slug, content, tags, status, created_at, updated_at) "
                "VALUES(1, 1, %s, %s, %s, %s, 'LISTO', %s, %s) ON CONFLICT (post_id) DO NOTHING",
                (
                    "Bienvenido a mi blog de desarrollo",
                    "bienvenido-a-mi-blog",
                    "## Bienvenido\n\nEste es mi espacio para compartir aprendizajes, proyectos y experiencias construyendo software.\n\n```js\nconsole.log('Hola desde Josue Dev');\n```\n\nGracias por visitar mi portafolio.",
                    ["bienvenida", "desarrollo", "portafolio"],
                    now,
                    now,
                ),
            )
            cur.execute("SELECT setval(pg_get_serial_sequence('blogs', 'blog_id'), COALESCE((SELECT MAX(blog_id) FROM blogs), 1))")
            cur.execute("SELECT setval(pg_get_serial_sequence('posts', 'post_id'), COALESCE((SELECT MAX(post_id) FROM posts), 1))")


init_schema()
seed_data()


@app.get("/")
def root():
    return {"message": "API CMS lista. Visita /docs"}
