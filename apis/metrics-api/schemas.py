from pydantic import BaseModel, Field
from datetime import datetime

class VisitCreate(BaseModel):
    blog_id: int = Field(..., ge=1, description="El ID del blog")
    page_path: str = Field(..., max_length=200, pattern=r"^/", description="La ruta de la página vista, empieza con /")
    visitor_id: str = Field(..., min_length=8, max_length=64, pattern=r"^[a-zA-Z0-9\-]+$", description="Código anónimo del visitante")

class VisitResponse(BaseModel):
    visit_id: str = Field(..., description="Identificador de MongoDB (24 caracteres hexadecimales)")
    visited_at: datetime = Field(..., description="Fecha y hora en UTC asignada por el servidor")
