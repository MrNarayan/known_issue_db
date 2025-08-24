#!/usr/bin/env python3
"""
Sample Data Generator for Known Issue Database

This script populates the database with sample issues for testing and demonstration.
"""

import sys
import os
from datetime import datetime, timedelta

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from app.database import SessionLocal, create_tables
from app.models import Issue, Category, Priority, Status

def create_sample_data():
    """Create sample issues in the database"""
    
    # Ensure tables exist
    create_tables()
    
    # Sample issues data
    sample_issues = [
        {
            "title": "Login page crashes on mobile devices",
            "description": "Users report that the login page crashes when accessed from mobile devices running iOS 15+ and Android 12+. The issue appears to be related to the new authentication flow implementation.",
            "category": Category.BUG,
            "priority": Priority.HIGH,
            "status": Status.IN_PROGRESS,
            "tags": "mobile, authentication, crash, ios, android",
            "resolution": "Identified memory leak in the authentication service. Working on a fix that should be deployed next week."
        },
        {
            "title": "Add dark mode support",
            "description": "Implement dark mode theme for better user experience and accessibility. Should include automatic switching based on system preferences.",
            "category": Category.FEATURE,
            "priority": Priority.MEDIUM,
            "status": Status.OPEN,
            "tags": "ui, theme, accessibility, dark-mode",
            "resolution": None
        },
        {
            "title": "API response time increased by 300%",
            "description": "The main API endpoints are responding much slower than usual. Response times have increased from 200ms to 800ms on average.",
            "category": Category.PERFORMANCE,
            "priority": Priority.CRITICAL,
            "status": Status.OPEN,
            "tags": "api, performance, slow, response-time",
            "resolution": None
        },
        {
            "title": "Update user documentation",
            "description": "The current user documentation is outdated and missing several new features. Need to update screenshots and add examples for the new dashboard.",
            "category": Category.DOCUMENTATION,
            "priority": Priority.LOW,
            "status": Status.OPEN,
            "tags": "documentation, user-guide, screenshots",
            "resolution": None
        },
        {
            "title": "SQL injection vulnerability in search endpoint",
            "description": "Security audit revealed a potential SQL injection vulnerability in the user search functionality. Immediate fix required.",
            "category": Category.SECURITY,
            "priority": Priority.CRITICAL,
            "status": Status.RESOLVED,
            "tags": "security, sql-injection, search, vulnerability",
            "resolution": "Fixed by implementing parameterized queries and input validation. Deployed to production immediately."
        },
        {
            "title": "Email notifications not working",
            "description": "Users are not receiving email notifications for important events. This affects password resets, account confirmations, and daily digests.",
            "category": Category.BUG,
            "priority": Priority.HIGH,
            "status": Status.RESOLVED,
            "tags": "email, notifications, smtp, delivery",
            "resolution": "SMTP server configuration was incorrect. Updated settings and emails are now being delivered successfully."
        },
        {
            "title": "Implement user activity logging",
            "description": "Add comprehensive logging of user activities for security monitoring and audit purposes. Should track login attempts, data access, and administrative actions.",
            "category": Category.FEATURE,
            "priority": Priority.MEDIUM,
            "status": Status.IN_PROGRESS,
            "tags": "logging, security, audit, monitoring",
            "resolution": "Basic logging implemented. Working on advanced filtering and reporting features."
        },
        {
            "title": "Database connection pool exhausted",
            "description": "Under high load, the application runs out of available database connections, causing errors and degraded performance.",
            "category": Category.PERFORMANCE,
            "priority": Priority.HIGH,
            "status": Status.OPEN,
            "tags": "database, connection-pool, performance, scalability",
            "resolution": None
        },
        {
            "title": "Missing error handling in file upload",
            "description": "File upload functionality doesn't properly handle large files or network interruptions, leading to incomplete uploads and poor user experience.",
            "category": Category.BUG,
            "priority": Priority.MEDIUM,
            "status": Status.OPEN,
            "tags": "file-upload, error-handling, user-experience",
            "resolution": None
        },
        {
            "title": "Add multi-language support",
            "description": "Implement internationalization (i18n) to support multiple languages including Spanish, French, German, and Japanese.",
            "category": Category.FEATURE,
            "priority": Priority.LOW,
            "status": Status.OPEN,
            "tags": "i18n, internationalization, languages, localization",
            "resolution": None
        }
    ]
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_count = db.query(Issue).count()
        if existing_count > 0:
            print(f"Database already contains {existing_count} issues. Skipping sample data creation.")
            return
        
        # Create sample issues
        for issue_data in sample_issues:
            # Set creation date to be spread out over the last 30 days
            days_ago = len(sample_issues) - sample_issues.index(issue_data)
            created_date = datetime.now() - timedelta(days=days_ago)
            
            issue = Issue(
                title=issue_data["title"],
                description=issue_data["description"],
                category=issue_data["category"],
                priority=issue_data["priority"],
                status=issue_data["status"],
                tags=issue_data["tags"],
                resolution=issue_data["resolution"],
                created_date=created_date
            )
            
            db.add(issue)
        
        # Commit all changes
        db.commit()
        print(f"✅ Successfully created {len(sample_issues)} sample issues!")
        print("🎯 You can now run the application and see the sample data.")
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("📊 Creating sample data for Known Issue Database...")
    create_sample_data()
    print("\n🚀 To start the application, run: python run.py")
