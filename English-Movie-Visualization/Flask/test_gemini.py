import google.generativeai as genai

GOOGLE_API_KEY = "AIzaSyCjzvzC-rRyWTdoA6YiHCXFpd2hBT9Bvcw"
genai.configure(api_key=GOOGLE_API_KEY)

print("--- Testing Gemini Connection ---")
try:
    # List models to see what's available
    print("Available models:")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
    
    # Try a simple generation with 1.5-flash
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Say hello!")
    print(f"\nTest Response: {response.text}")
except Exception as e:
    print(f"\nDetailed Error: {str(e)}")

