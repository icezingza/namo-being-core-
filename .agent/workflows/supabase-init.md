---
description: skill สำหรับเริ่มต้นโปรเจกต์ Supabase และเชื่อมต่อกับระบบ
---

# Supabase Initialization Skill

## ขั้นตอนการทำงาน

1. **ตรวจสอบ .env**
// turbo

```powershell
if (Test-Path .env) { Get-Content .env | Select-String "SUPABASE" } else { echo ".env not found" }
```

1. **สร้าง Table ใน Supabase Dashboard**

```sql
create table ai_logs (
  id uuid default uuid_generate_v4() primary key,
  created_at timestamp with time zone default now(),
  user_input text,
  ai_response text,
  metadata jsonb
);
```

1. **ติดตั้ง Dependencies**
// turbo

```powershell
pip install supabase python-dotenv
```
