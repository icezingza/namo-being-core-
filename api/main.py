# file: api/main.py

import os
import sys
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Import NRE modules
from core.modules.nre_logic import (
    AdaptiveEvolutionCore,
    DynamicAtmosphereGenerator,
    EmotionalMatrix,
    ContextDetector
)

# Import Gemini
import google.generativeai as genai

load_dotenv()

# ===== Initialize =====
app = FastAPI(
    title="Namo AI API",
    description="Backend API for Namo AI Chat with NRE Engine",
    version="1.0.0"
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Gemini
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(os.getenv("GEMINI_MODEL", "gemini-1.5-flash"))
else:
    model = None
    print("Warning: GOOGLE_API_KEY not found")

# Initialize NRE Engine
evo_core = AdaptiveEvolutionCore()
atmosphere = DynamicAtmosphereGenerator()
emotions = EmotionalMatrix()
detector = ContextDetector()

# ===== Pydantic Models =====
class ChatRequest(BaseModel):
    message: str
    user_id: str = "anonymous"

class ChatResponse(BaseModel):
    response: str
    nre_state: str
    context: str
    timestamp: str

# ===== Helper Functions =====
def construct_prompt(context: str) -> str:
    state = evo_core.current_state
    atm_text = atmosphere.generate(state)
    
    return (
        f"# SYSTEM: You are Namo AI, an intelligent and empathetic assistant.\n"
        f"[Current State]: {state} (Evolution Cycle: {evo_core.evolution_cycle})\n"
        f"[Atmosphere]: {atm_text}\n"
        f"[Context]: {context.upper()}\n"
        f"[Emotional Metrics]: Intimacy={emotions.intimacy:.2f}, Tension={emotions.tension:.2f}\n\n"
        f"Respond naturally and helpfully. Be conversational but insightful."
    )

# ===== Routes =====
@app.get("/")
async def root():
    return {
        "name": "Namo AI API",
        "version": "1.0.0",
        "nre_state": evo_core.current_state,
        "status": "online"
    }

@app.get("/health")
async def health():
    return {"status": "healthy", "gemini": model is not None}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not model:
        raise HTTPException(status_code=500, detail="Gemini not configured")
    
    user_input = request.message
    
    # 1. Process with NRE Engine
    context = detector.detect(user_input)
    emotions.update(context)
    evo_status = evo_core.absorb_emotion(user_input)
    
    # 2. Generate response with Gemini
    system_prompt = construct_prompt(context)
    
    try:
        full_prompt = [
            {'role': 'user', 'parts': [system_prompt, "\n\n# USER INPUT\n", user_input]}
        ]
        response = model.generate_content(
            full_prompt,
            generation_config=genai.types.GenerationConfig(temperature=0.85)
        )
        ai_response = response.text
    except Exception as e:
        ai_response = f"I apologize, but I encountered an error: {str(e)}"
    
    # 3. Return response
    return ChatResponse(
        response=ai_response,
        nre_state=evo_core.current_state,
        context=context,
        timestamp=datetime.utcnow().isoformat()
    )

@app.get("/nre/status")
async def nre_status():
    return {
        "state": evo_core.current_state,
        "evolution_cycle": evo_core.evolution_cycle,
        "emotional_resonance": evo_core.emotional_resonance_index,
        "emotions": {
            "tension": emotions.tension,
            "intimacy": emotions.intimacy,
            "dominance": emotions.dominance
        }
    }

# ===== Run Server =====
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
