from fastapi import APIRouter, HTTPException, Query, status, Depends
from typing import Optional
from schemas import PostCreate, PostUpdate, PostResponse, PostListResponse, PostStatus
from services.services import PostService
from auth import get_current_user

router = APIRouter(tags=["Posts"])
service = PostService()

@router.post("/blogs/{blog_id}/posts", response_model=PostResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
def create_post(blog_id: int, post: PostCreate):
    try:
        return service.create(blog_id, post)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.get("/blogs/{blog_id}/posts", response_model=PostListResponse)
def list_posts(blog_id: int, status: Optional[PostStatus] = None, limit: int = Query(20, ge=1), offset: int = Query(0, ge=0)):
    return service.list_posts(blog_id, status, limit, offset)

@router.get("/posts/{post_id}", response_model=PostResponse)
def get_post(post_id: int):
    try:
        return service.get(post_id)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/posts/{post_id}", response_model=PostResponse, dependencies=[Depends(get_current_user)])
def update_post(post_id: int, post_update: PostUpdate):
    try:
        return service.update(post_id, post_update)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.post("/posts/{post_id}/mark-ready", response_model=PostResponse, dependencies=[Depends(get_current_user)])
def mark_post_ready(post_id: int):
    try:
        return service.change_status(post_id, PostStatus.LISTO)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.post("/posts/{post_id}/back-to-draft", response_model=PostResponse, dependencies=[Depends(get_current_user)])
def post_back_to_draft(post_id: int):
    try:
        return service.change_status(post_id, PostStatus.BORRADOR)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(get_current_user)])
def delete_post(post_id: int):
    try:
        service.delete(post_id)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
