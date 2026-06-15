"""
FlashFeed - Campus Feedback System
Main application entry point using Factory Pattern
"""

from app_factory import create_app

# Create application instance using factory pattern
app = create_app()

if __name__ == '__main__':
    print("=" * 50)
    print("FlashFeed - Campus Feedback System")
    print("=" * 50)
    print("Starting application...")
    print("Access the app at: http://localhost:5000")
    print("Default Admin: username='admin', password='admin123'")
    print("=" * 50)
    
    app.run(debug=True, port=5000)