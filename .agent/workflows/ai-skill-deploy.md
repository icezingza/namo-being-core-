---
description: skill สำหรับเชื่อมต่อ AI Logic เข้ากับระบบ Fullstack
---

# AI Skill Deploy

## ขั้นตอนการทำงาน

1. **ทดสอบ Engine**
// turbo

```powershell
python -c "from core.modules.nre_logic import *; print('NRE Logic OK')"
```

1. **โค้ดตัวอย่าง: บันทึก log ลง Supabase**

```python
from supabase import create_client
import os

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))

def log_interaction(user_input, ai_response):
    supabase.table("ai_logs").insert({
        "user_input": user_input,
        "ai_response": ai_response
    }).execute()
```

1. **ใช้งาน E2B (Code Sandbox)**

```python
from e2b import Sandbox
# E2B_API_KEY จาก .env จะถูกใช้อัตโนมัติ
```
