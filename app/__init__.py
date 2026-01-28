"""DEWA Store V2.0 - Flask Application Factory"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_migrate import Migrate
import logging
from logging.handlers import RotatingFileHandler
import os

db = SQLAlchemy()
jwt = JWTManager()
migrate = Migrate()
logger = logging.getLogger(__name__)


def create_app(config_name='development'):
    """Application factory function"""
    
    # Get the base directory for serving static files
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    frontend_dir = os.path.join(base_dir, 'frontend')
    
    app = Flask(__name__, static_folder=frontend_dir, static_url_path='')
    
    # Load configuration
    from app.config import config_dict
    app.config.from_object(config_dict.get(config_name, config_dict['development']))
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    CORS(app, origins=app.config.get('CORS_ORIGINS', '*'))
    
    # Setup logging
    setup_logging(app)
    
    # Register blueprints
    from app.routes import offer_bp, partner_bp, user_bp, auth_bp
    app.register_blueprint(offer_bp.bp)
    app.register_blueprint(offer_bp.categories_bp)
    app.register_blueprint(partner_bp.bp)
    app.register_blueprint(user_bp.bp)
    app.register_blueprint(auth_bp.bp)
    
    # Serve frontend
    @app.route('/')
    def serve_index():
        from flask import send_file
        return send_file(os.path.join(frontend_dir, 'index.html'))
    
    # Serve static files (CSS, JS, etc.)
    @app.route('/<path:path>')
    def serve_static(path):
        from flask import send_file, send_from_directory
        file_path = os.path.join(frontend_dir, path)
        if os.path.isfile(file_path):
            return send_from_directory(frontend_dir, path)
        # Return index.html for single-page app routing
        return send_file(os.path.join(frontend_dir, 'index.html'))
    
    # Health check endpoint
    @app.route('/health', methods=['GET'])
    def health_check():
        return {'status': 'UP', 'message': 'DEWA Store V2.0 is running'}, 200
    
    # Create database tables
    with app.app_context():
        db.create_all()
        logger.info("Database tables created/verified")
    
    return app


def setup_logging(app):
    """Setup logging configuration"""
    
    if not app.debug:
        if not os.path.exists('logs'):
            os.mkdir('logs')
        
        file_handler = RotatingFileHandler(
            app.config.get('LOG_FILE', 'logs/application.log'),
            maxBytes=10485760,  # 10MB
            backupCount=10
        )
        
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)
        app.logger.setLevel(logging.INFO)
        
        logger.info("========================================")
        logger.info("DEWA Store V2.0 Application Started")
        logger.info("========================================")
