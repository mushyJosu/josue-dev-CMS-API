from fastapi import APIRouter, HTTPException, status, Depends, BackgroundTasks
from typing import List
from schemas import BlogCreate, BlogUpdate, BlogResponse
from services.services import BlogService
from services.rebuild_notifier import notify_content_change
from auth import get_current_user

router = APIRouter(tags=["Blogs"])
service = BlogService()


@router.get("/blogs", response_model=List[BlogResponse], dependencies=[Depends(get_current_user)])
def list_blogs():
    return service.list_all()


@router.post("/blogs", response_model=BlogResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
def create_blog(blog: BlogCreate, background_tasks: BackgroundTasks):
    try:
        created = service.create(blog)
        background_tasks.add_task(notify_content_change, "blog-created", created["blog_id"])
        return created
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/blogs/{blog_id}", response_model=BlogResponse)
def get_blog(blog_id: int):
    try:
        return service.get(blog_id)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/blogs/{blog_id}", response_model=BlogResponse, dependencies=[Depends(get_current_user)])
def update_blog(blog_id: int, blog_update: BlogUpdate, background_tasks: BackgroundTasks):
    try:
        updated = service.update(blog_id, blog_update)
        background_tasks.add_task(notify_content_change, "blog-updated", blog_id)
        return updated
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
