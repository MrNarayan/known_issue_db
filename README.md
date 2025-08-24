# Known Issue Database Search System

A Python-based web application for searching and managing a database of known issues, bugs, and solutions.

## Features

- **Fast Search**: Quick search through issues by title, description, tags, and status
- **Advanced Filtering**: Filter by category, priority, status, and date ranges
- **Issue Management**: Add, edit, and update issue records
- **Tag System**: Categorize issues with tags for better organization
- **User Interface**: Clean, responsive web interface built with FastAPI and Jinja2
- **Database**: SQLite database with SQLAlchemy ORM

## Project Structure

```
known_issue_db/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── models.py            # Database models
│   ├── database.py          # Database connection and setup
│   ├── schemas.py           # Pydantic schemas
│   ├── crud.py              # Database operations
│   └── templates/           # HTML templates
│       ├── base.html
│       ├── index.html
│       ├── search.html
│       └── issue_detail.html
├── data/
│   └── issues.db            # SQLite database
├── requirements.txt          # Python dependencies
├── run.py                   # Application runner
└── README.md                # This file
```

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python run.py
   ```
4. Open your browser and navigate to `http://localhost:8000`

## Usage

### Search Issues
- Use the search bar to find issues by keywords
- Apply filters for category, priority, status, and date ranges
- View search results with pagination

### Manage Issues
- Add new issues with title, description, category, priority, and tags
- Edit existing issues
- Update issue status and resolution details

### Database Schema
The system stores issues with the following fields:
- **ID**: Unique identifier
- **Title**: Issue title/summary
- **Description**: Detailed description
- **Category**: Issue category (e.g., Bug, Feature, Documentation)
- **Priority**: Priority level (Low, Medium, High, Critical)
- **Status**: Current status (Open, In Progress, Resolved, Closed)
- **Tags**: Comma-separated tags for categorization
- **Created Date**: When the issue was created
- **Updated Date**: Last modification date
- **Resolution**: Solution or workaround details

## API Endpoints

- `GET /`: Main search interface
- `GET /search`: Search issues with query parameters
- `GET /issue/{id}`: View issue details
- `POST /issue/`: Create new issue
- `PUT /issue/{id}`: Update existing issue
- `DELETE /issue/{id}`: Delete issue

## Technologies Used

- **Backend**: FastAPI (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML templates with Jinja2
- **Validation**: Pydantic for data validation
- **Server**: Uvicorn ASGI server

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this project.

## License

This project is open source and available under the MIT License.
