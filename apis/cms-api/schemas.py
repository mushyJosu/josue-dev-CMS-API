from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum

class PostStatus(str, Enum):
    BORRADOR = "BORRADOR"
    LISTO = "LISTO"

class BlogBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=300)

class BlogCreate(BlogBase): pass
class BlogUpdate(BlogBase): pass
class BlogResponse(BlogBase):
    blog_id: int
    created_at: datetime

class PostBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=150)
    slug: str = Field(..., max_length=100, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    content: str = Field(..., min_length=1)
    tags: List[str] = Field(default_factory=list)

class PostCreate(PostBase): pass
class PostUpdate(PostBase): pass
class PostResponse(PostBase):
    post_id: int
    blog_id: int
    status: PostStatus
    created_at: datetime
    updated_at: datetime

class PostListResponse(BaseModel):
    items: List[PostResponse]
    total: int

class Section(BaseModel):
    title: str = Field("", max_length=120)
    content: str = Field("", max_length=4000)
    order: int = Field(..., ge=1)
    enabled: bool = True

class LandingBase(BaseModel):
    headline: str = Field(..., min_length=5, max_length=120)
    summary: Optional[str] = Field(None, max_length=300)
    intro_md: Optional[str] = Field(None, max_length=2000)
    show_recent_posts: bool = True
    recent_posts_limit: int = Field(5, ge=1, le=12)
    sections: List[Section] = Field(default_factory=list)

class LandingCreate(LandingBase): pass
class LandingResponse(LandingBase):
    updated_at: datetime

class BuildResponse(BaseModel):
    build_id: str
    built_at: datetime
    preview_url: str

class MetricsResponse(BaseModel):
    blog_id: int
    views_total: int
    unique_visitors: int
