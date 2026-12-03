import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from controller import visits_controller, graphql_controller, auth_controller
from auth import get_current_user
from repository.db import init_schema

init_schema()

app = FastAPI(title="API de Métricas (metrics-api)", version="1.0.0")

origins = [o.strip() for o in os.getenv("CORS_ORIGINS", "https://mushyjosu.github.io").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_controller.router, prefix="/api/v1")
app.include_router(visits_controller.router, prefix="/api/v1")
app.include_router(graphql_controller.graphql_app, prefix="/graphql", dependencies=[Depends(get_current_user)])

@app.get("/")
def root():
    return {"message": "API de Métricas lista. REST en /docs, GraphQL en /graphql"}
