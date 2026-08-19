"""
Financial Fraud Detection System
Main Flask Application

A real-time fraud detection system using machine learning.
Detects fraudulent credit card transactions with high accuracy.
"""

from flask import Flask, render_template
from config import DevelopmentConfig
from src.routes import bp as api_bp
from src.database import db

def create_app(config=None):
    """
    Application factory function.
    
    Args:
        config: Configuration object (defaults to DevelopmentConfig)
    
    Returns:
        Flask: Configured Flask application
    """
    app = Flask(__name__, 
                template_folder='templates',
                static_folder='static')
    
    # Load configuration
    if config is None:
        config = DevelopmentConfig()
    app.config.from_object(config)
    
    # Initialize database
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(api_bp)
    
    # Create tables on startup
    with app.app_context():
        db.create_all()
    
    # Home route
    @app.route('/')
    def index():
        """Render main dashboard."""
        return render_template('index.html')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return {'error': 'Not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        return {'error': 'Internal server error'}, 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
