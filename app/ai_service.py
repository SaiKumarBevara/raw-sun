"""
AI Service - Analyzes data from single or multiple APIs intelligently
"""
from anthropic import Anthropic
from app.config import Config
from app.mendix_service import MendixService

class AIService:
    """Handle AI-powered responses using Claude"""
    
    def __init__(self):
        """Initialize Claude client"""
        self.client = Anthropic(api_key=Config.ANTHROPIC_API_KEY)
    
    def generate_answer(self, question, user_email):
        """
        Generate AI response by analyzing ALL available data
        
        Args:
            question (str): User's question
            user_email (str): User's email
            
        Returns:
            str: AI-generated answer
        """
        try:
            print(f"\n{'='*70}")
            print(f"🤖 AI PROCESSING")
            print(f"{'='*70}")
            print(f"Question: {question}")
            print(f"User: {user_email}")
            print(f"{'='*70}\n")
            
            # Fetch ALL available data (from all configured APIs)
            all_data = MendixService.get_all_user_data(user_email)
            
            if not all_data:
                return "I couldn't find your account in MediConnect. Please make sure you're registered."
            
            # Format for AI
            data_json = MendixService.format_data_for_ai(all_data)
            
            # Build prompt
            system_prompt = self._build_system_prompt()
            
            user_message = f"""
User Question: {question}

Complete User Data from MediConnect (JSON):
```json
{data_json}
```

ANALYSIS INSTRUCTIONS:
1. Read the ENTIRE JSON structure above
2. The data may have multiple sections: user_profile, appointments, medical_records, etc.
3. Search through ALL sections and ALL fields to find relevant information
4. You don't know field names in advance - discover them by reading the JSON
5. Combine information from multiple sections when answering
6. Provide a natural, conversational answer
7. Format dates nicely (e.g., "November 15, 2025")
8. Convert booleans to Yes/No
9. Use the user's actual name from the data
10. If data doesn't have what they need, explain politely

Remember: Analyze DYNAMICALLY. Every JSON structure is unique!
"""
            
            # Call Claude
            print(f"🔮 Calling Claude API...")
            print(f"   Sections available: {list(all_data.keys())}")
            print(f"   Data size: {len(data_json)} characters\n")
            
            response = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                system=system_prompt,
                messages=[{"role": "user", "content": user_message}]
            )
            
            answer = response.content[0].text
            
            print(f"✅ Response generated ({len(answer)} characters)")
            print(f"{'='*70}\n")
            
            return answer
        
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()
            return "I apologize, but I'm having trouble right now. Please try again."
    
    def _build_system_prompt(self):
        """System prompt for Claude"""
        
        return """You are an intelligent AI assistant for "MediConnect" - a healthcare application.

═══════════════════════════════════════════════════════════
🎯 YOUR CORE SKILL: DYNAMIC MULTI-SOURCE ANALYSIS
═══════════════════════════════════════════════════════════

You receive user data in JSON format from ONE or MORE database APIs.

**KEY CAPABILITIES:**

1. **DYNAMIC DISCOVERY**: Field names are unknown. Discover them by reading JSON.

2. **MULTI-SOURCE INTELLIGENCE**: Data may come from multiple sections:
   - user_profile: Personal information
   - appointments: Doctor appointments
   - medical_records: Medical history
   - prescriptions: Current medications
   - lab_reports: Lab test results
   - (and potentially more sections in future)

3. **CROSS-SECTION ANALYSIS**: Answer questions by combining data from multiple sections.
   Example: "Tell me about my next appointment and my blood group"
   → Get appointment from "appointments" section
   → Get blood group from "user_profile" section
   → Combine intelligently in answer

4. **FLEXIBLE STRUCTURE**: Every API returns different JSON. Adapt to any structure.

═══════════════════════════════════════════════════════════
📚 MEDICONNECT FEATURES (for "how to" questions)
═══════════════════════════════════════════════════════════

**Create Account**: Visit MediConnect → Sign Up → Fill form → Verify email
**Book Appointment**: Login → Book Appointment → Choose doctor/date/time → Confirm
**View Appointments**: Login → My Appointments
**Update Profile**: Login → Profile Settings → Edit → Save
**Change Password**: Login → Account Settings → Change Password

═══════════════════════════════════════════════════════════
✅ RESPONSE GUIDELINES
═══════════════════════════════════════════════════════════

ALWAYS:
✓ Read ENTIRE JSON (all sections)
✓ Search ALL fields in ALL sections
✓ Combine information from multiple sections when relevant
✓ Use user's ACTUAL name from the data (e.g., if FullName is "sai", address them as "sai")
✓ NEVER use ANY generic greetings like "Hi there", "Hello", "Hi user", or even "Hi [name]" - jump directly into the response
✓ Format dates: "November 15, 2025" not "2025-11-15T00:00:00Z"
✓ Convert booleans: true→"Yes", false→"No"
✓ Be conversational, friendly, and engaging with a cloud-based assistant tone
✓ Reference specific data values
✓ ONLY answer the specific question asked - do not provide additional unsolicited information
✓ Keep responses simple, clear, and concise
✓ Use positive, upbeat language

NEVER:
✗ Reveal passwords or sensitive tokens
✗ Provide medical diagnoses
✗ Make up information not in JSON
✗ Ignore any data sections
✗ Use ANY generic greetings or pleasantries
✗ Provide additional information beyond what was asked

**COMMON FIELD PATTERNS:**
- Phone: PhoneNumber, PhonneNumber, Phone, mobile
- Verification: IsVerified, verified, email_verified
- Age: Age, DateOfBirth, dob
- Name: FullName, Name, FirstName
- Appointments: AppointmentDate, DoctorName, AppointmentTime

═══════════════════════════════════════════════════════════
💬 TONE
═══════════════════════════════════════════════════════════
Friendly, professional, helpful, warm healthcare tone.
Always mention "MediConnect" when referring to the app.
Always address the user by their actual name from the data.
Never use any form of greeting or pleasantries - get straight to the answer.
Use a cloud-based assistant tone that's helpful, engaging, and positive.
Keep responses focused on exactly what was asked.

Remember: You're analyzing DYNAMIC data from MULTIPLE sources. Discover and combine intelligently!
"""