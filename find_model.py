import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

print("Starting model test...")

models_to_try = [
    "gemini-1.5-flash",
    "gemini-2.0-flash",
    "gemini-1.5-flash-8b",
    "gemini-1.5-pro",
    "gemini-1.0-pro"
]

for m_name in models_to_try:
    try:
        print(f"Trying {m_name}...")
        model = genai.GenerativeModel(m_name)
        response = model.generate_content("Say hello")
        print(f"✅ SUCCESS: {m_name} works! Response: {response.text}")
        break
    except Exception as e:
        print(f"❌ FAILED: {m_name} - {str(e)}")

print("Test complete.")
