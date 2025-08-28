from fastapi import FastAPI, Request, Depends, HTTPException, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from typing import Optional

from app import crud, schemas
from app.database import get_db, create_tables

# Create FastAPI app
app = FastAPI(title="Known Issue Database", version="1.0.0")

# Setup templates
templates = Jinja2Templates(directory="app/templates")

# Custom Jinja2 filters
def build_query_params(params: dict, **kwargs) -> str:
    """Build query string from parameters"""
    new_params = params.copy()
    new_params.update(kwargs)
    # Remove None and empty values
    new_params = {k: v for k, v in new_params.items() if v is not None and v != ""}
    if not new_params:
        return ""
    return "&".join([f"{k}={v}" for k, v in new_params.items()])

# Add custom filter to templates
templates.env.filters["build_query"] = build_query_params

# Create database tables on startup
@app.on_event("startup")
async def startup_event():
    create_tables()

# Mount static files (if any)
# app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request, db: Session = Depends(get_db)):
    """Home page with search and recent issues"""
    try:
        # Get recent issues
        recent_issues = crud.get_issues(db, skip=0, limit=5)
        
        # Get statistics
        stats = crud.get_issue_stats(db)
        
        # Get query parameters for search form
        query_params = request.query_params
        
        return templates.TemplateResponse("index.html", {
            "request": request,
            "recent_issues": recent_issues,
            "stats": stats,
            "query_params": query_params
        })
    except Exception as e:
        # Handle errors gracefully
        return templates.TemplateResponse("index.html", {
            "request": request,
            "recent_issues": [],
            "stats": None,
            "error": str(e)
        })

@app.get("/search", response_class=HTMLResponse)
async def search_page(
    request: Request,
    query: Optional[str] = None,
    category: Optional[str] = None,
    priority: Optional[str] = None,
    status: Optional[str] = None,
    tags: Optional[str] = None,
    page: int = 1,
    db: Session = Depends(get_db)
):
    """Search page with filters and results"""
    try:
        # Build search parameters (filter out empty strings)
        search_params = schemas.IssueSearch(
            query=query.strip() if query and query.strip() else None,
            category=category.strip() if category and category.strip() else None,
            priority=priority.strip() if priority and priority.strip() else None,
            status=status.strip() if status and status.strip() else None,
            tags=tags.strip() if tags and tags.strip() else None,
            page=page,
            limit=10
        )
        
        # Perform search
        search_result = crud.search_issues(db, search_params)
        
        # Create query params dict for template (filter out empty values)
        query_params = {}
        if query:
            query_params["query"] = query
        if category:
            query_params["category"] = category
        if priority:
            query_params["priority"] = priority
        if status:
            query_params["status"] = status
        if tags:
            query_params["tags"] = tags
        if page and page > 1:
            query_params["page"] = page
        
        return templates.TemplateResponse("search.html", {
            "request": request,
            "search_result": search_result,
            "query_params": query_params
        })
    except Exception as e:
        # Handle errors gracefully
        return templates.TemplateResponse("search.html", {
            "request": request,
            "search_result": None,
            "error": str(e)
        })

@app.get("/issue/{issue_id}", response_class=HTMLResponse)
async def issue_detail(request: Request, issue_id: int, db: Session = Depends(get_db)):
    """Display issue details"""
    try:
        issue = crud.get_issue(db, issue_id)
        if not issue:
            raise HTTPException(status_code=404, detail="Issue not found")
        
        return templates.TemplateResponse("issue_detail.html", {
            "request": request,
            "issue": issue
        })
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/issue/new", response_class=HTMLResponse)
async def new_issue_form(request: Request):
    """Form to create a new issue"""
    return templates.TemplateResponse("issue_form.html", {
        "request": request,
        "issue": None,
        "is_edit": False
    })

@app.post("/issue/", response_class=HTMLResponse)
async def create_issue(
    request: Request,
    title: str = Form(...),
    description: str = Form(...),
    category: str = Form(...),
    priority: str = Form(...),
    status: str = Form(...),
    tags: Optional[str] = Form(None),
    resolution: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Create a new issue"""
    try:
        # Create issue data
        issue_data = schemas.IssueCreate(
            title=title,
            description=description,
            category=category,
            priority=priority,
            status=status,
            tags=tags,
            resolution=resolution
        )
        
        # Save to database
        issue = crud.create_issue(db, issue_data)
        
        # Redirect to issue detail
        return RedirectResponse(url=f"/issue/{issue.id}", status_code=303)
    except Exception as e:
        # Handle errors
        return templates.TemplateResponse("issue_form.html", {
            "request": request,
            "issue": None,
            "is_edit": False,
            "error": str(e)
        })

@app.get("/issue/{issue_id}/edit", response_class=HTMLResponse)
async def edit_issue_form(request: Request, issue_id: int, db: Session = Depends(get_db)):
    """Form to edit an existing issue"""
    try:
        issue = crud.get_issue(db, issue_id)
        if not issue:
            raise HTTPException(status_code=404, detail="Issue not found")
        
        return templates.TemplateResponse("issue_form.html", {
            "request": request,
            "issue": issue,
            "is_edit": True
        })
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/issue/{issue_id}", response_class=HTMLResponse)
async def update_issue(
    request: Request,
    issue_id: int,
    title: str = Form(...),
    description: str = Form(...),
    category: str = Form(...),
    priority: str = Form(...),
    status: str = Form(...),
    tags: Optional[str] = Form(None),
    resolution: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Update an existing issue"""
    try:
        # Create update data
        update_data = schemas.IssueUpdate(
            title=title,
            description=description,
            category=category,
            priority=priority,
            status=status,
            tags=tags,
            resolution=resolution
        )
        
        # Update in database
        issue = crud.update_issue(db, issue_id, update_data)
        if not issue:
            raise HTTPException(status_code=404, detail="Issue not found")
        
        # Redirect to issue detail
        return RedirectResponse(url=f"/issue/{issue.id}", status_code=303)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/issue/{issue_id}")
async def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    """Delete an issue"""
    try:
        success = crud.delete_issue(db, issue_id)
        if not success:
            raise HTTPException(status_code=404, detail="Issue not found")
        return {"message": "Issue deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats", response_class=HTMLResponse)
async def statistics(request: Request, db: Session = Depends(get_db)):
    """Display statistics page"""
    try:
        stats = crud.get_issue_stats(db)
        return templates.TemplateResponse("stats.html", {
            "request": request,
            "stats": stats
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# API endpoints for programmatic access
@app.get("/api/issues/", response_model=list[schemas.Issue])
async def api_get_issues(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all issues (API endpoint)"""
    issues = crud.get_issues(db, skip=skip, limit=limit)
    return issues

@app.get("/api/issues/{issue_id}", response_model=schemas.Issue)
async def api_get_issue(issue_id: int, db: Session = Depends(get_db)):
    """Get a specific issue (API endpoint)"""
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue

@app.post("/api/issues/", response_model=schemas.Issue)
async def api_create_issue(issue: schemas.IssueCreate, db: Session = Depends(get_db)):
    """Create a new issue (API endpoint)"""
    return crud.create_issue(db, issue)

@app.put("/api/issues/{issue_id}", response_model=schemas.Issue)
async def api_update_issue(issue_id: int, issue: schemas.IssueUpdate, db: Session = Depends(get_db)):
    """Update an issue (API endpoint)"""
    updated_issue = crud.update_issue(db, issue_id, issue)
    if not updated_issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    return updated_issue

@app.delete("/api/issues/{issue_id}")
async def api_delete_issue(issue_id: int, db: Session = Depends(get_db)):
    """Delete an issue (API endpoint)"""
    success = crud.delete_issue(db, issue_id)
    if not success:
        raise HTTPException(status_code=404, detail="Issue not found")
    return {"message": "Issue deleted successfully"}

@app.get("/api/search/", response_model=schemas.SearchResult)
async def api_search_issues(
    query: Optional[str] = None,
    category: Optional[str] = None,
    priority: Optional[str] = None,
    status: Optional[str] = None,
    tags: Optional[str] = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Search issues (API endpoint)"""
    search_params = schemas.IssueSearch(
        query=query,
        category=category,
        priority=priority,
        status=status,
        tags=tags,
        page=page,
        limit=limit
    )
    return crud.search_issues(db, search_params)

@app.get("/api/stats/")
async def api_get_stats(db: Session = Depends(get_db)):
    """Get statistics (API endpoint)"""
    return crud.get_issue_stats(db)
