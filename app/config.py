"""
Application configuration - Flexible for single or multiple APIs
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for MediConnect AI Assistant"""
    
    # Anthropic Claude API Key
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')
    
    # Mendix Base URL
    MENDIX_BASE_URL = os.getenv('MENDIX_BASE_URL', 'http://localhost:8080')
    
    # Primary User API (always used)
    MENDIX_USER_API = os.getenv('MENDIX_USER_API', '/rest/loginservice/v1/Login/UserInfo')
    
    # Optional Additional APIs (add when you create them in Mendix)
    # These will be automatically used if configured, otherwise ignored
    MENDIX_APPOINTMENTS_API = os.getenv('MENDIX_APPOINTMENTS_API', None)
    MENDIX_MEDICAL_RECORDS_API = os.getenv('MENDIX_MEDICAL_RECORDS_API', None)
    MENDIX_PRESCRIPTIONS_API = os.getenv('MENDIX_PRESCRIPTIONS_API', None)
    MENDIX_LAB_REPORTS_API = os.getenv('MENDIX_LAB_REPORTS_API', None)
    
    # Flask Configuration
    DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    PORT = int(os.getenv('PORT', 5000))
    
    @staticmethod
    def get_full_url(endpoint):
        """Build full URL from base URL and endpoint"""
        if not endpoint:
            return None
        base = Config.MENDIX_BASE_URL.rstrip('/')
        endpoint = endpoint.lstrip('/')
        return f"{base}/{endpoint}"
    
    @staticmethod
    def validate():
        """Validate required environment variables"""
        if not os.getenv('ANTHROPIC_API_KEY'):
            raise ValueError("Missing required environment variable: ANTHROPIC_API_KEY")