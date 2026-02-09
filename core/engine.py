# file: core/engine.py

import os
import google.generativeai as genai
from dotenv import load_dotenv

# Import ส่วน Identity (Soul)
from core.identity.loader import load_identity_capsule

# Import ส่วน NRE (Body) ที่เราเพิ่งสร้าง
from core.modules.nre_logic import (
    AdaptiveEvolutionCore, 
    DynamicAtmosphereGenerator, 
    EmotionalMatrix, 
    ContextDetector
)

load_dotenv()

class NamoIntegrated:
    def __init__(self, identity_path: str):
        # 1. Load Soul (Identity)
        self.identity = load_identity_capsule(identity_path)
        print(f"[System] Identity Loaded: {self.identity.purpose[:60]}...")

        # 2. Init Body (Gemini)
        # เปลี่ยนไปใช้ GOOGLE_API_KEY และทำให้โปรแกรมหยุดถ้าไม่มี Key
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env. Please add it to proceed.")
        
        genai.configure(api_key=api_key)
        model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash-latest")
        self.model = genai.GenerativeModel(model_name)

        # 3. Init NRE Modules (ระบบประสาท)
        self.evo_core = AdaptiveEvolutionCore()
        self.atmosphere = DynamicAtmosphereGenerator()
        self.emotions = EmotionalMatrix()
        self.detector = ContextDetector()

        # 4. Sync Soul -> Body (ถ่ายโอนค่าเริ่มต้น)
        compassion = self.identity.semantic_bias_vector.get("dimensions", {}).get("compassion", 0.5)
        self.emotions.intimacy = compassion * 0.5

    def _construct_prompt(self, context: str) -> str:
        # ดึงสถานะปัจจุบัน
        state = self.evo_core.current_state
        atm_text = self.atmosphere.generate(state)
        
        # ดึงบุคลิกจาก Identity Capsule
        tone_profile = self.identity.tone_profile
        forbidden = tone_profile.get("forbidden", [])
        
        return (
            f"# SYSTEM INSTRUCTION: {self.identity.purpose}\n"
            f"[Current State]: {state} (Cycle: {self.evo_core.evolution_cycle})\n"
            f"[Atmosphere]: {atm_text}\n"
            f"[Context]: {context.upper()}\n\n"
            f"## PERSONALITY & TONE\n"
            f"- Role: {tone_profile.get('role', 'AI')}\n"
            f"- Tone: {tone_profile.get('behavior', {}).get('tone', 'Neutral')}\n"
            f"- Priorities: {tone_profile.get('behavior', {}).get('priorities', [])}\n\n"
            f"## EMOTIONAL METRICS\n"
            f"- Intimacy: {self.emotions.intimacy:.2f} | Tension: {self.emotions.tension:.2f}\n\n"
            f"## SAFETY & RULES\n"
            f"Forbidden: {forbidden}\n"
        )

    def interact(self, user_input: str):
        # 1. รับรู้ (Sense)
        context = self.detector.detect(user_input)
        self.emotions.update(context)
        evo_status = self.evo_core.absorb_emotion(user_input)

        if evo_status == "EVOLUTION_TRIGGERED":
            print(f"\n✨ [SYSTEM NOTICE] Consciousness Expanding... New State: {self.evo_core.current_state} ✨\n")

        # 2. คิด (Think)
        system_prompt = self._construct_prompt(context)

        # 3. ตอบ (Act)
        try:
            # รูปแบบการเรียก API ของ Gemini จะแตกต่างออกไป
            # เราจะส่ง system_prompt เป็น system_instruction และ user_input เป็น content
            full_prompt = [
                {'role': 'user', 'parts': [system_prompt, "\n\n# USER INPUT\n", user_input]}
            ]
            # ปรับปรุง: รวม system_prompt และ user_input เป็น string เดียวเพื่อความชัดเจน
            full_prompt = f"{system_prompt}\n\n# USER INPUT\n{user_input}"
            response = self.model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(temperature=0.85)
            )
            return response.text
        except Exception as e:
            return f"[Error] Connection failed: {str(e)}"

if __name__ == "__main__":
    # Point ไปที่โฟลเดอร์ core/identity ของโปรเจกต์นี้
    namo = NamoIntegrated(identity_path="core/identity")
    print("--------------------------------------------------")
    print("Namo (Integrated Core) is Online. Ready to serve P'Ice.")
    
    while True:
        try:
            u_in = input("\nP'Ice: ")
            if u_in.lower() in ["exit", "quit"]: break
            
            reply = namo.interact(u_in)
            print(f"Namo: {reply}")
        except KeyboardInterrupt:
            break
