"""
Main Flask routes - FULLY DYNAMIC VERSION
"""
from flask import request, jsonify, current_app
from app import create_app
from app.ai_service import AIService
from app.mendix_service import MendixService

app = create_app()
ai_service = AIService()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "MediConnect AI Assistant - Dynamic Edition",
        "version": "2.0"
    })

@app.route('/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint - FULLY DYNAMIC
    
    Expected JSON body:
    {
        "email": "user@example.com",
        "question": "Your question here"
    }
    
    Returns:
    {
        "answer": "AI generated response",
        "user_email": "user@example.com",
        "status": "success"
    }
    """
    try:
        # Validate request
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        user_email = data.get('email')
        user_question = data.get('question')
        
        # Validate required fields
        if not user_email or not user_question:
            return jsonify({
                "error": "Both 'email' and 'question' fields are required",
                "example": {
                    "email": "user@example.com",
                    "question": "What is my name?"
                }
            }), 400
        
        print(f"\n{'='*70}")
        print(f"📨 NEW CHAT REQUEST")
        print(f"{'='*70}")
        print(f"Email: {user_email}")
        print(f"Question: {user_question}")
        print(f"{'='*70}\n")
        
        # AI will fetch all data and analyze it dynamically
        ai_answer = ai_service.generate_answer(user_question, user_email)
        
        # Return response
        return jsonify({
            "answer": ai_answer,
            "user_email": user_email,
            "status": "success"
        })
    
    except Exception as e:
        print(f"❌ Error in chat endpoint: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500

@app.route('/test-mendix', methods=['GET'])
def test_mendix():
    """
    Test endpoint to verify Mendix API connection
    Usage: GET /test-mendix?email=user@example.com
    """
    email = request.args.get('email')
    
    if not email:
        return jsonify({
            "error": "Email parameter required",
            "usage": "/test-mendix?email=user@example.com"
        }), 400
    
    # Fetch all available data
    all_data = MendixService.get_all_user_data(email)
    
    if all_data:
        return jsonify({
            "status": "success",
            "message": "Successfully connected to Mendix APIs",
            "data_sections": list(all_data.keys()),
            "user_data": all_data
        })
    else:
        return jsonify({
            "status": "failed",
            "message": "Could not fetch user data from Mendix",
            "email": email
        }), 404

@app.route('/api-status', methods=['GET'])
def api_status():
    """
    Check which Mendix APIs are available
    Usage: GET /api-status?email=user@example.com
    """
    email = request.args.get('email', 'test@example.com')
    
    status = {
        "user_profile_api": "unknown",
        "appointments_api": "unknown",
        "medical_records_api": "unknown",
        "prescriptions_api": "unknown"
    }
    
    # Test each API
    try:
        user_data = MendixService.get_user_data(email)
        status["user_profile_api"] = "available" if user_data else "no_data"
    except:
        status["user_profile_api"] = "unavailable"
    
    try:
        appointments = MendixService.get_user_appointments(email)
        status["appointments_api"] = "available" if appointments else "no_data"
    except:
        status["appointments_api"] = "unavailable"
    
    try:
        records = MendixService.get_user_medical_records(email)
        status["medical_records_api"] = "available" if records else "no_data"
    except:
        status["medical_records_api"] = "unavailable"
    
    try:
        prescriptions = MendixService.get_user_prescriptions(email)
        status["prescriptions_api"] = "available" if prescriptions else "no_data"
    except:
        status["prescriptions_api"] = "unavailable"
    
    return jsonify({
        "api_status": status,
        "tested_with_email": email
    })