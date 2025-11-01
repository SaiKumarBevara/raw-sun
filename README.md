# Mendix AI Chatbot Backend

AI-powered chatbot backend for Mendix doctor appointment application.

## Setup Instructions

### 1. Install Python
- Download from [python.org](https://www.python.org/downloads/)
- Version 3.10 or higher required

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
1. Copy `.env.example` to `.env`
2. Fill in your API keys and Mendix URL

### 5. Run the Application
```bash
python run.py
```

Server will start at: http://localhost:5000

## API Endpoints

### POST /chat
Chat with AI about your Mendix app

**Request:**
```json
{
  "email": "user@example.com",
  "question": "How do I book an appointment?"
}
```

**Response:**
```json
{
  "answer": "To book an appointment...",
  "user_email": "user@example.com",
  "status": "success"
}
```

### GET /health
Health check endpoint

### GET /test-mendix?email=user@example.com
Test Mendix API connection

## Project Structure
```
app/
├── __init__.py         # App factory
├── main.py            # Flask routes
├── config.py          # Configuration
├── ai_service.py      # OpenAI integration
└── mendix_service.py  # Mendix API calls
```

## Deployment
See deployment guide in docs/

## Support
For issues, contact your development team.