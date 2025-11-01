"""
Service for interacting with Mendix APIs - FLEXIBLE VERSION
✅ Works with SINGLE API now
✅ Easy to add more APIs in future
✅ AI automatically combines data from all available APIs
"""
import requests
import json
from app.config import Config

class MendixService:
    """Handle all Mendix API interactions - dynamically adapts to available APIs"""
    
    @staticmethod
    def call_api(url, email, api_name="API"):
        """
        Universal method to call any Mendix API
        Works with ANY JSON structure returned
        
        Args:
            url (str): Full API URL
            email (str): User's email
            api_name (str): Friendly name for logging
            
        Returns:
            dict or list or None: API response (any structure)
        """
        if not url:
            return None
            
        try:
            params = {'Email': email}
            
            print(f"📡 Calling {api_name}")
            print(f"   URL: {url}")
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                # Handle array response
                if isinstance(data, list):
                    if len(data) > 0:
                        print(f"   ✅ Got array with {len(data)} items")
                        return data
                    else:
                        print(f"   ⚠️  Empty array returned")
                        return None
                
                # Handle object response
                elif isinstance(data, dict):
                    print(f"   ✅ Got object with {len(data)} fields")
                    return data
                
                else:
                    print(f"   ✅ Got data: {type(data)}")
                    return data
                    
            elif response.status_code == 404:
                print(f"   ⚠️  404: No data found")
                return None
                
            else:
                print(f"   ❌ Error {response.status_code}")
                return None
                
        except requests.exceptions.ConnectionError:
            print(f"   ❌ Connection failed - Is Mendix app running?")
            return None
        except requests.exceptions.Timeout:
            print(f"   ❌ Timeout - API not responding")
            return None
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return None
    
    @staticmethod
    def get_all_user_data(email):
        """
        MASTER METHOD: Fetch data from ALL available APIs
        
        This method is INTELLIGENT:
        - Always calls the main User API (required)
        - Automatically calls any additional APIs that are configured
        - Skips APIs that aren't configured (no error)
        - Combines all data into one structure
        - Works with ANY JSON structure from any API
        
        Args:
            email (str): User's email
            
        Returns:
            dict: Combined data from all available APIs
                  {
                      "user_profile": {...},      # Always present
                      "appointments": [...],       # Only if API configured
                      "medical_records": [...],    # Only if API configured
                      ...
                  }
        """
        print(f"\n{'='*70}")
        print(f"🔄 FETCHING DATA FOR: {email}")
        print(f"{'='*70}\n")
        
        all_data = {}
        
        # ============================================================
        # 1. PRIMARY USER API (REQUIRED)
        # ============================================================
        print("1️⃣  PRIMARY USER API")
        user_url = Config.get_full_url(Config.MENDIX_USER_API)
        user_data = MendixService.call_api(user_url, email, "User Profile API")
        
        if user_data:
            # If API returns array, get first item
            if isinstance(user_data, list) and len(user_data) > 0:
                all_data["user_profile"] = user_data[0]
            else:
                all_data["user_profile"] = user_data
        else:
            print("❌ User not found - Cannot proceed\n")
            return None
        
        print()
        
        # ============================================================
        # 2. ADDITIONAL APIs (OPTIONAL - only if configured)
        # ============================================================
        
        # Appointments API (if you add it in future)
        if Config.MENDIX_APPOINTMENTS_API:
            print("2️⃣  APPOINTMENTS API")
            appointments_url = Config.get_full_url(Config.MENDIX_APPOINTMENTS_API)
            appointments = MendixService.call_api(appointments_url, email, "Appointments API")
            if appointments:
                all_data["appointments"] = appointments
            print()
        
        # Medical Records API (if you add it in future)
        if Config.MENDIX_MEDICAL_RECORDS_API:
            print("3️⃣  MEDICAL RECORDS API")
            records_url = Config.get_full_url(Config.MENDIX_MEDICAL_RECORDS_API)
            medical_records = MendixService.call_api(records_url, email, "Medical Records API")
            if medical_records:
                all_data["medical_records"] = medical_records
            print()
        
        # Prescriptions API (if you add it in future)
        if Config.MENDIX_PRESCRIPTIONS_API:
            print("4️⃣  PRESCRIPTIONS API")
            prescriptions_url = Config.get_full_url(Config.MENDIX_PRESCRIPTIONS_API)
            prescriptions = MendixService.call_api(prescriptions_url, email, "Prescriptions API")
            if prescriptions:
                all_data["prescriptions"] = prescriptions
            print()
        
        # Lab Reports API (if you add it in future)
        if Config.MENDIX_LAB_REPORTS_API:
            print("5️⃣  LAB REPORTS API")
            lab_url = Config.get_full_url(Config.MENDIX_LAB_REPORTS_API)
            lab_reports = MendixService.call_api(lab_url, email, "Lab Reports API")
            if lab_reports:
                all_data["lab_reports"] = lab_reports
            print()
        
        # ============================================================
        # ADD MORE APIs HERE IN FUTURE
        # Just follow the same pattern:
        # if Config.YOUR_NEW_API:
        #     data = MendixService.call_api(url, email, "Your API Name")
        #     if data:
        #         all_data["your_section_name"] = data
        # ============================================================
        
        print(f"{'='*70}")
        print(f"✅ DATA COLLECTION COMPLETE")
        print(f"   APIs called: {len(all_data)}")
        print(f"   Sections available: {list(all_data.keys())}")
        print(f"{'='*70}\n")
        
        return all_data
    
    @staticmethod
    def format_data_for_ai(all_data):
        """
        Format all data as JSON for AI analysis
        Works with ANY structure - completely dynamic
        Removes sensitive fields automatically
        
        Args:
            all_data (dict): Combined data from all APIs
            
        Returns:
            str: Clean JSON string for AI
        """
        if not all_data:
            return "No user data available."
        
        # Sensitive field names to exclude (case-insensitive check)
        sensitive_keywords = ['password', 'token', 'secret', 'apikey', 'api_key']
        
        def is_sensitive(field_name):
            """Check if field name contains sensitive keywords"""
            field_lower = field_name.lower()
            return any(keyword in field_lower for keyword in sensitive_keywords)
        
        def clean_data(data):
            """Recursively clean any data structure"""
            if isinstance(data, dict):
                return {
                    k: '[REDACTED]' if is_sensitive(k) else clean_data(v)
                    for k, v in data.items()
                }
            elif isinstance(data, list):
                return [clean_data(item) for item in data]
            else:
                return data
        
        # Clean all data
        clean_all_data = clean_data(all_data)
        
        # Convert to JSON string
        json_string = json.dumps(clean_all_data, indent=2, default=str)
        
        print(f"📊 DATA FORMATTED FOR AI:")
        print(f"   Sections: {list(clean_all_data.keys())}")
        print(f"   Total size: {len(json_string)} characters")
        
        return json_string