# 🚀 Quick Start Guide

## Prerequisites
- Python 3.8+ installed
- pip package manager

## Installation & Setup

### 1. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 2. Create Sample Data (Optional)
```bash
python3 sample_data.py
```

### 3. Run the Application
```bash
python3 run.py
```

Or use the startup script:
```bash
./start.sh
```

## Access the Application

- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Interactive API**: http://localhost:8000/redoc

## Features

✅ **Search Issues**: Find issues by title, description, tags, and status  
✅ **Advanced Filtering**: Filter by category, priority, status, and date ranges  
✅ **Issue Management**: Add, edit, and update issue records  
✅ **Tag System**: Categorize issues with tags for better organization  
✅ **Statistics**: View issue statistics and analytics  
✅ **REST API**: Full API for programmatic access  

## Sample Data

The application comes with 10 sample issues covering:
- Bug reports
- Feature requests
- Documentation updates
- Performance issues
- Security vulnerabilities

## Project Structure

```
known_issue_db/
├── app/                    # Application code
│   ├── main.py           # FastAPI application
│   ├── models.py         # Database models
│   ├── schemas.py        # Pydantic schemas
│   ├── crud.py           # Database operations
│   ├── database.py       # Database configuration
│   └── templates/        # HTML templates
├── data/                  # Database files
├── requirements.txt       # Python dependencies
├── run.py                # Application runner
├── sample_data.py        # Sample data generator
├── test_app.py           # Test script
└── start.sh              # Startup script
```

## Testing

Run the test suite to verify everything works:
```bash
python3 test_app.py
```

## Troubleshooting

- **Port already in use**: Change the port in `run.py`
- **Database errors**: Delete the `data/` folder and restart
- **Import errors**: Make sure all dependencies are installed

## Next Steps

1. Customize the issue categories and priorities
2. Add user authentication
3. Implement email notifications
4. Add file attachments
5. Create custom reports

---

🎉 **You're all set!** The Known Issue Database is ready to use.
