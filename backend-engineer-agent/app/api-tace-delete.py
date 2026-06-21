import os
import json
import urllib.request
import urllib.error

def trace_api_key():
    # Grab the key from your Windows environment variables
    api_key = os.environ.get("GOOGLE_API_KEY")
    
    if not api_key:
        print("Error: GOOGLE_API_KEY environment variable is not set or not accessible.")
        return

    print(f"Testing API Key starting with: {api_key[:10]}...\n")

    # TEST 1: Verify it is an active Gemini/Generative Language Key
    gemini_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    try:
        req = urllib.request.Request(gemini_url)
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                print("✅ STATUS: This is a valid, active Google AI Studio / Gemini API key.")
    except urllib.error.HTTPError as e:
        print(f"❌ STATUS: Gemini API check failed (HTTP {e.code}). The key might be invalid or restricted.")

    # TEST 2: The "Error Leak" Trick
    # We hit an arbitrary API to force Google to give us a detailed error containing the Project ID.
    test_url = f"https://translation.googleapis.com/language/translate/v2?key={api_key}&q=test&target=es"
    try:
        req = urllib.request.Request(test_url)
        with urllib.request.urlopen(req) as response:
            print("⚠️ Cloud Translation API is actually enabled. We couldn't trigger the error leak.")
    except urllib.error.HTTPError as e:
        try:
            error_data = json.loads(e.read().decode())
            error_message = error_data.get('error', {}).get('message', '')
            
            print("\n--- Diagnostic Results ---")
            if "project" in error_message.lower():
                print("🎯 BINGO! We forced the backend to reveal the project details.")
                print(f"Raw Error Message: {error_message}")
                print("\nLook closely at the error message above for a number (usually 12 digits). That is your Project Number.")
            else:
                print(f"Could not extract project number. Raw error: {error_message}")
        except Exception:
            print("Could not parse the error response.")

if __name__ == "__main__":
    trace_api_key()