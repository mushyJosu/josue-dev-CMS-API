from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Section(BaseModel):
    title: str = ""
    content: str = ""
    order: int = Field(..., ge=1)
    enabled: bool = True

class Landing(BaseModel):
    headline: str = Field(..., min_length=5, max_length=120)
    summary: Optional[str] = Field(None, max_length=300)
    intro_md: Optional[str] = None
    cta_primary_label: Optional[str] = None
    cta_primary_url: Optional[str] = None
    cta_secondary_label: Optional[str] = None
    cta_secondary_url: Optional[str] = None
    show_recent_posts: bool = True
    recent_posts_limit: int = 5
    sections: List[Section] = Field(default_factory=list)

class Post(BaseModel):
    post_id: int = Field(..., ge=1)
    title: str = Field(..., min_length=5, max_length=150)
    slug: str = Field(..., max_length=100, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    content: str = Field(..., min_length=1)
    tags: List[str] = Field(default_factory=list)

class BuildRequest(BaseModel):
    blog_id: int = Field(..., ge=1)
    landing: Optional[Landing] = None
    posts: List[Post]

class BuildResponse(BaseModel):
    build_id: str
    blog_id: int
    built_at: datetime
    pages_count: int
    preview_url: str
