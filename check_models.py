import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: API Key not found in .env file!")
else:
    print("✅ API Key found. Checking models...")
    genai.configure(api_key=api_key)

    try:
        print("\n--- Available Gemini Models ---")
        for m in genai.list_models():
            # We only want models that can generate text/content
            if 'generateContent' in m.supported_generation_methods:
                print(f"Model Name: {m.name}")
        print("-------------------------------")
    except Exception as e:
        print(f"❌ Connection Error: {e}")