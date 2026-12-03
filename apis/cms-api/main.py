import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controller import blogs_controller, posts_controller, landing_controller, build_controller, metrics_controller, auth_controller
from repository.db import blogs_db, posts_db, landing_db
from repository.repositories import DEFAULT_LANDING
from datetime import datetime, timezone

app = FastAPI(title="API del CMS (cms-api)", version="1.0.0")

origins = [o.strip() for o in os.getenv("CORS_ORIGINS", "http://localhost:4321,http://localhost:5173").split(",") if o.strip()]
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

def seed_data():
    if 1 not in blogs_db:
        now = datetime.now(timezone.utc)
        blogs_db[1] = {
            "blog_id": 1,
            "name": "Josue Dev",
            "description": "Portafolio y blog personal de desarrollo de Josue.",
            "created_at": now,
        }
    if "singleton" not in landing_db:
        landing_db["singleton"] = {**DEFAULT_LANDING, "updated_at": datetime.now(timezone.utc)}
    if len(posts_db) == 0:
        now = datetime.now(timezone.utc)
        posts_db[1] = {
            "post_id": 1,
            "blog_id": 1,
            "title": "Bienvenido a mi blog de desarrollo",
            "slug": "bienvenido-a-mi-blog",
            "content": "## Bienvenido\n\nEste es mi espacio para compartir aprendizajes, proyectos y experiencias construyendo software.\n\n```js\nconsole.log('Hola desde Josue Dev');\n```\n\nGracias por visitar mi portafolio.",
            "tags": ["bienvenida", "desarrollo", "portafolio"],
            "status": "LISTO",
            "created_at": now,
            "updated_at": now,
        }

seed_data()

@app.get("/")
def root():
    return {"message": "API CMS lista. Visita /docs"}
