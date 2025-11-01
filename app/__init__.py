"""
Initialize the Flask application
"""
from flask import Flask
from flask_cors import CORS
from app.config import Config

def create_app():
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Enable CORS for Mendix to call this API
    CORS(app)
    
    # Register routes
    from app import main
    
    return app