from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from schemas import BlogCreate, BlogUpdate, BlogResponse
from services.services import BlogService
from auth import get_current_user

router = APIRouter(tags=["Blogs"])
service = BlogService()

@router.get("/blogs", response_model=List[BlogResponse], dependencies=[Depends(get_current_user)])
def list_blogs():
    return service.list_all()

@router.post("/blogs", response_model=BlogResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
def create_blog(blog: BlogCreate):
    try:
        return service.create(blog)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.get("/blogs/{blog_id}", response_model=BlogResponse)
def get_blog(blog_id: int):
    try:
        return service.get(blog_id)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/blogs/{blog_id}", response_model=BlogResponse, dependencies=[Depends(get_current_user)])
def update_blog(blog_id: int, blog_update: BlogUpdate):
    try:
        return service.update(blog_id, blog_update)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
