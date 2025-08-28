from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, text
from typing import List, Optional
from . import models, schemas
import math

def create_issue(db: Session, issue: schemas.IssueCreate) -> models.Issue:
    db_issue = models.Issue(**issue.model_dump())
    db.add(db_issue)
    db.commit()
    db.refresh(db_issue)
    return db_issue

def get_issue(db: Session, issue_id: int) -> Optional[models.Issue]:
    return db.query(models.Issue).filter(models.Issue.id == issue_id).first()

def get_issues(db: Session, skip: int = 0, limit: int = 100) -> List[models.Issue]:
    return db.query(models.Issue).offset(skip).limit(limit).all()

def search_issues(db: Session, search_params: schemas.IssueSearch) -> schemas.SearchResult:
    try:
        query = db.query(models.Issue)
        
        # Apply search filters
        if search_params.query:
            search_term = f"%{search_params.query}%"
            query = query.filter(
                or_(
                    models.Issue.title.ilike(search_term),
                    models.Issue.description.ilike(search_term),
                    models.Issue.tags.ilike(search_term)
                )
            )
        
        if search_params.category:
            # Handle both string and enum values
            if isinstance(search_params.category, str):
                if search_params.category.strip():
                    try:
                        category_enum = models.Category(search_params.category)
                        query = query.filter(models.Issue.category == category_enum)
                    except ValueError:
                        # If invalid category, skip this filter
                        pass
            else:
                # Already an enum
                query = query.filter(models.Issue.category == search_params.category)
        
        if search_params.priority:
            # Handle both string and enum values
            if isinstance(search_params.priority, str):
                if search_params.priority.strip():
                    try:
                        priority_enum = models.Priority(search_params.priority)
                        query = query.filter(models.Issue.priority == priority_enum)
                    except ValueError:
                        # If invalid priority, skip this filter
                        pass
            else:
                # Already an enum
                query = query.filter(models.Issue.priority == search_params.priority)
        
        if search_params.status:
            # Handle both string and enum values
            if isinstance(search_params.status, str):
                if search_params.status.strip():
                    try:
                        status_enum = models.Status(search_params.status)
                        query = query.filter(models.Issue.status == status_enum)
                    except ValueError:
                        # If invalid status, skip this filter
                        pass
            else:
                # Already an enum
                query = query.filter(models.Issue.status == search_params.status)
        
        if search_params.tags:
            query = query.filter(models.Issue.tags.ilike(f"%{search_params.tags}%"))
        
        # Get total count
        total = query.count()
        
        # Apply pagination
        offset = (search_params.page - 1) * search_params.limit
        issues = query.offset(offset).limit(search_params.limit).all()
        
        # Calculate pagination info
        pages = math.ceil(total / search_params.limit)
        
        return schemas.SearchResult(
            issues=issues,
            total=total,
            page=search_params.page,
            limit=search_params.limit,
            pages=pages
        )
    except Exception as e:
        # Handle errors gracefully
        raise

def update_issue(db: Session, issue_id: int, issue_update: schemas.IssueUpdate) -> Optional[models.Issue]:
    db_issue = get_issue(db, issue_id)
    if not db_issue:
        return None
    
    update_data = issue_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_issue, field, value)
    
    db.commit()
    db.refresh(db_issue)
    return db_issue

def delete_issue(db: Session, issue_id: int) -> bool:
    db_issue = get_issue(db, issue_id)
    if not db_issue:
        return False
    
    db.delete(db_issue)
    db.commit()
    return True

def get_issue_stats(db: Session) -> dict:
    """Get statistics about issues"""
    total_issues = db.query(models.Issue).count()
    open_issues = db.query(models.Issue).filter(models.Issue.status == models.Status.OPEN).count()
    resolved_issues = db.query(models.Issue).filter(models.Issue.status == models.Status.RESOLVED).count()
    
    # Count by priority
    priority_counts = {}
    for priority in models.Priority:
        count = db.query(models.Issue).filter(models.Issue.priority == priority).count()
        priority_counts[priority.value] = count
    
    # Count by category
    category_counts = {}
    for category in models.Category:
        count = db.query(models.Issue).filter(models.Issue.category == category).count()
        category_counts[category.value] = count
    
    return {
        "total": total_issues,
        "open": open_issues,
        "resolved": resolved_issues,
        "by_priority": priority_counts,
        "by_category": category_counts
    }
