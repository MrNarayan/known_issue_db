from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from .models import Priority, Status, Category

class IssueBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1)
    category: Category = Category.BUG
    priority: Priority = Priority.MEDIUM
    status: Status = Status.OPEN
    tags: Optional[str] = Field(None, max_length=500)
    resolution: Optional[str] = None

class IssueCreate(IssueBase):
    pass

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, min_length=1)
    category: Optional[Category] = None
    priority: Optional[Priority] = None
    status: Optional[Status] = None
    tags: Optional[str] = Field(None, max_length=500)
    resolution: Optional[str] = None

class Issue(IssueBase):
    id: int
    created_date: datetime
    updated_date: Optional[datetime] = None

    class Config:
        from_attributes = True

class IssueSearch(BaseModel):
    query: Optional[str] = None
    category: Optional[Category] = None
    priority: Optional[Priority] = None
    status: Optional[Status] = None
    tags: Optional[str] = None
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)

class SearchResult(BaseModel):
    issues: List[Issue]
    total: int
    page: int
    limit: int
    pages: int
