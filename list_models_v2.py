import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

try:
    print("--- Available Models ---")
    models = list(genai.list_models())
    for m in models:
        print(f"Name: {m.name}")
        print(f"  Description: {m.description}")
        print(f"  Methods: {m.supported_generation_methods}")
    print("--- End ---")
except Exception as e:
    print(f"Error: {e}")
