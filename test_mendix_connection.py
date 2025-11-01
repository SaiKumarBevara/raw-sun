"""
Test script to verify Mendix API connection
Run this before starting the main application
"""
import requests
import json
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

MENDIX_API_URL = os.getenv('MENDIX_API_URL')

def test_connection():
    """Test connection to Mendix API"""
    
    print("=" * 70)
    print(" " * 20 + "MENDIX API CONNECTION TEST")
    print("=" * 70)
    
    # Your test email from the screenshot
    test_email = "subashjs@lowcodelabs.in"
    
    print(f"\n✓ Testing URL: {MENDIX_API_URL}")
    print(f"✓ Testing with email: {test_email}")
    
    try:
        # Prepare request
        params = {'Email': test_email}
        print(f"\n→ Sending GET request...")
        print(f"→ Full URL: {MENDIX_API_URL}?Email={test_email}")
        
        # Make the request
        response = requests.get(
            MENDIX_API_URL,
            params=params,
            timeout=10
        )
        
        print(f"→ Response Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("\n" + "=" * 70)
            print("✅ SUCCESS! Connection to Mendix API is working!")
            print("=" * 70)
            
            data = response.json()
            
            # Handle array response (your API returns a list)
            if isinstance(data, list) and len(data) > 0:
                user = data[0]
                
                print("\n📋 USER INFORMATION RECEIVED:")
                print("-" * 70)
                print(f"Full Name:       {user.get('FullName')}")
                print(f"Email:           {user.get('Email')}")
                print(f"User ID:         {user.get('UserID')}")
                print(f"Phone:           {user.get('PhonneNumber')}")
                print(f"Age:             {user.get('Age')}")
                print(f"Gender:          {user.get('Gender')}")
                print(f"Blood Group:     {user.get('BloodGroup')}")
                print(f"Marital Status:  {user.get('MaritalStatus')}")
                print(f"Account Active:  {user.get('Active')}")
                print(f"Email Verified:  {user.get('IsVerified')}")
                print(f"Created Date:    {user.get('createdDate')}")
                
                print("\n📊 ALL AVAILABLE FIELDS:")
                print("-" * 70)
                for key, value in user.items():
                    if key != 'Password':  # Don't display password hash
                        value_type = type(value).__name__
                        print(f"  • {key:25} ({value_type:8}) : {value}")
                
                print("\n" + "=" * 70)
                print("✅ Your Mendix API is configured correctly!")
                print("✅ You can now run the main application with: python run.py")
                print("=" * 70)
                
            elif isinstance(data, list) and len(data) == 0:
                print("\n❌ API returned empty array")
                print("No user found with that email")
                
            else:
                print("\n⚠️  Unexpected response format:")
                print(json.dumps(data, indent=2))
                
        elif response.status_code == 404:
            print(f"\n❌ User not found with email: {test_email}")
            print("Make sure this email exists in your Mendix database")
            
        elif response.status_code == 401:
            print("\n❌ Authentication error (401)")
            print("Your API might require authentication")
            
        elif response.status_code == 500:
            print("\n❌ Server error (500)")
            print("Check your Mendix application logs")
            print(f"Response: {response.text}")
            
        else:
            print(f"\n❌ Unexpected status code: {response.status_code}")
            print(f"Response: {response.text}")
        
    except requests.exceptions.ConnectionError:
        print("\n" + "=" * 70)
        print("❌ CONNECTION ERROR!")
        print("=" * 70)
        print("\nCould not connect to Mendix API.")
        print("\n⚠️  TROUBLESHOOTING CHECKLIST:")
        print("  1. ☐ Is your Mendix app running?")
        print("  2. ☐ Can you access http://localhost:8080 in your browser?")
        print("  3. ☐ Is the REST service published and enabled?")
        print("  4. ☐ Is the URL in .env file correct?")
        print(f"\n📍 Current URL: {MENDIX_API_URL}")
        print("\n💡 Try opening this in your browser:")
        print(f"   http://localhost:8080/rest/loginservice/v1/Login/UserInfo?Email=subashjs@lowcodelabs.in")
        print("=" * 70)
        
    except requests.exceptions.Timeout:
        print("\n❌ REQUEST TIMEOUT!")
        print("The request took too long. Check if your Mendix app is responding.")
        
    except json.JSONDecodeError:
        print("\n❌ INVALID JSON RESPONSE!")
        print("The API didn't return valid JSON")
        print(f"Raw response: {response.text[:200]}")
        
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        import traceback
        print("\nFull error details:")
        print(traceback.format_exc())
    
    print("\n")

def test_with_custom_email():
    """Allow user to test with different email"""
    
    print("\n" + "=" * 70)
    print("CUSTOM EMAIL TEST")
    print("=" * 70)
    
    custom_email = input("\nEnter an email to test (or press Enter to skip): ").strip()
    
    if not custom_email:
        print("Skipped custom email test")
        return
    
    try:
        params = {'Email': custom_email}
        print(f"\n→ Testing with: {custom_email}")
        
        response = requests.get(
            MENDIX_API_URL,
            params=params,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list) and len(data) > 0:
                print(f"✅ Found user: {data[0].get('FullName')}")
            else:
                print("❌ No user found")
        else:
            print(f"❌ Status: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("\n" + "=" * 70)
        print("❌ ERROR: .env file not found!")
        print("=" * 70)
        print("\nPlease create a .env file with:")
        print("MENDIX_API_URL=http://localhost:8080/rest/loginservice/v1/Login/UserInfo")
        print("OPENAI_API_KEY=your-openai-key")
        print("=" * 70)
    elif not MENDIX_API_URL:
        print("\n" + "=" * 70)
        print("❌ ERROR: MENDIX_API_URL not found in .env file!")
        print("=" * 70)
        print("\nPlease add to your .env file:")
        print("MENDIX_API_URL=http://localhost:8080/rest/loginservice/v1/Login/UserInfo")
        print("=" * 70)
    else:
        # Run the main test
        test_connection()
        
        # Offer to test with custom email
        test_with_custom_email()
        
        print("\n✨ Testing complete!\n")