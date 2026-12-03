from fastapi import APIRouter, Depends
from auth import get_current_user

router = APIRouter(tags=["Build"])

# Endpoint legado: el build real se realiza vía builder-api. Se mantiene por compatibilidad.
@router.post("/blogs/{blog_id}/build", dependencies=[Depends(get_current_user)])
def build_site(blog_id: int):
    return {"message": "Usa builder-api para generar el sitio", "blog_id": blog_id}
