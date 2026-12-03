import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from controller import builds_controller, auth_controller

app = FastAPI(title="API del Builder (builder-api)", version="1.0.0")

origins = [o.strip() for o in os.getenv("CORS_ORIGINS", "http://localhost:4321,http://localhost:5173").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_controller.router, prefix="/api/v1")
app.include_router(builds_controller.router, prefix="/api/v1")

os.makedirs("workspace/builds", exist_ok=True)
app.mount("/api/v1/builds", StaticFiles(directory="workspace/builds", html=True), name="builds")

@app.get("/")
def root():
    return {"message": "API del Builder lista. Consulta /docs"}
