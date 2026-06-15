"""
Application Factory Pattern for FlashFeed
Creates and configures the Flask application with all blueprints and extensions
"""

from flask import Flask, render_template
from config import Config
from models.database import init_db

def create_app(config_class=Config):
    """
    Application Factory Function
    Creates and configures the Flask application instance
    
    Args:
        config_class: Configuration class to use (default: Config)
    
    Returns:
        Flask application instance
    """
    
    # Create Flask app instance
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize database
    with app.app_context():
        init_db()
    
    # Register blueprints (modularization)
    register_blueprints(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register template context processors
    register_context_processors(app)
    
    return app

def register_blueprints(app):
    """Register all application blueprints"""
    
    from routes.auth_routes import auth_bp
    from routes.feed_routes import feed_bp
    from routes.post_routes import post_bp
    from routes.report_routes import report_bp
    from routes.search_routes import search_bp
    from routes.profile_routes import profile_bp
    from routes.admin_routes import admin_bp
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(feed_bp)
    app.register_blueprint(post_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(admin_bp)
    
    print("[OK] All blueprints registered successfully")

def register_error_handlers(app):
    """Register error handlers for the application"""
    
    @app.errorhandler(404)
    def not_found_error(error):
        """Handle 404 errors"""
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        return render_template('errors/500.html'), 500
    
    @app.errorhandler(403)
    def forbidden_error(error):
        """Handle 403 errors"""
        return render_template('errors/403.html'), 403
    
    print("[OK] Error handlers registered")

def register_context_processors(app):
    """Register template context processors"""
    
    from controllers.auth_controller import AuthController
    from config import Config
    
    @app.context_processor
    def inject_user():
        """Inject current user into all templates"""
        return {
            'current_user': AuthController.get_current_user(),
            'is_authenticated': AuthController.is_authenticated(),
            'is_admin': AuthController.is_admin()
        }
    
    @app.context_processor
    def inject_config():
        """Inject config variables into templates"""
        return {
            'app_name': 'FlashFeed',
            'categories': Config.CATEGORIES
        }
    
    print("[OK] Context processors registered")

# Optional: Create different app configurations for testing
def create_test_app():
    """Create app instance for testing"""
    app = create_app()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    return app

def create_development_app():
    """Create app instance for development"""
    app = create_app()
    app.config['DEBUG'] = True
    return app

def create_production_app():
    """Create app instance for production"""
    app = create_app()
    app.config['DEBUG'] = False
    return app