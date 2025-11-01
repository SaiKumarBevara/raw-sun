"""
Application entry point
"""
from app.main import app
from app.config import Config

if __name__ == '__main__':
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("\nPlease check your .env file and ensure all required variables are set.")
        exit(1)
    
    # Run the application
    print(f"Starting server on port {Config.PORT}...")
    print(f"Debug mode: {Config.DEBUG}")
    print("\nServer is running! Press CTRL+C to stop.\n")
    
    app.run(
        host='0.0.0.0',
        port=Config.PORT,
        debug=Config.DEBUG
    )