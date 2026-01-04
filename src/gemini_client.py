# import os
# import google.generativeai as genai
# from dotenv import load_dotenv

# load_dotenv()
# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# def get_emoji_for_description(description):
#     try:
#         # 1. We added 'models/' prefix
#         # 2. We are using 'gemini-2.0-flash-exp' which is often very reliable for free tier
#         model = genai.GenerativeModel('models/gemini-2.0-flash-exp')

#         prompt = f"Return strictly one single emoji that best matches this description: '{description}'. Do not write any text, just the emoji."

#         response = model.generate_content(prompt)

#         if response.text:
#             return response.text.strip()

#     except Exception as e:
#         print(f"\n\nCRITICAL GEMINI ERROR: {e}\n\n") # This makes it easier to see in terminal
#         return "💰"

#     return "💰"


import random

def get_emoji_for_description(description):
    """
    OFFLINE MODE: Simulates AI behavior using simple keywords.
    Use this when API quota is exceeded (Error 429).
    """
    text = description.lower()
    
    # Simple keyword matching
    if any(x in text for x in ["food", "burger", "pizza", "sushi", "dinner", "lunch"]):
        return "🍔"
    elif any(x in text for x in ["car", "gas", "fuel", "uber", "taxi", "drive"]):
        return "🚗"
    elif any(x in text for x in ["game", "steam", "playstation", "xbox"]):
        return "🎮"
    elif any(x in text for x in ["movie", "cinema", "netflix", "film"]):
        return "🎬"
    elif any(x in text for x in ["home", "rent", "bill", "electric", "water"]):
        return "🏠"
    elif any(x in text for x in ["gym", "workout", "sport", "fitness"]):
        return "💪"
    elif any(x in text for x in ["flight", "plane", "travel", "hotel"]):
        return "✈️"
        
    # Default fallback
    return "💰"