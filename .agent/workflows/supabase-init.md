---
description: skill สำหรับเริ่มต้นโปรเจกต์ Supabase และเชื่อมต่อกับระบบ
---

# Supabase Initialization Skill

Skill นี้จะช่วยพี่ไอซ์ตั้งค่าโปรเจกต์ Supabase ให้พร้อมสำหรับการทำงานร่วมกับ AI

## ขั้นตอนการทำงาน

1. **ตรวจสอบความพร้อมของ .env**
// turbo
เช็คว่ามีไฟล์ `.env` และตัวแปรที่จำเป็นหรือไม่:
```powershell
if (Test-Path .env) {
    Get-Content .env | Select-String "GOOGLE_API_KEY", "SUPABASE_URL", "SUPABASE_ANON_KEY"
} else {
    echo "Warning: .env file not found!"
}
```

2. **แนะนำการสร้าง Table ใน Supabase**
พี่ไอซ์ต้องไปที่ Supabase Dashboard แล้วรันคำสั่ง SQL นี้ครับ:
```sql
-- สร้างตารางสำหรับเก็บ AI Interactions
create table ai_logs (
  id uuid default uuid_generate_v4() primary key,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  user_input text,
  ai_response text,
  metadata jsonb
);
```

3. **ติดตั้ง Dependencies**
// turbo
รันคำสั่งเพื่อติดตั้ง library ที่จำเป็น:
```powershell
pip install supabase
```

4. **ยืนยันการตั้งค่า**
เมื่อเสร็จแล้ว พี่ไอซ์สามารถแจ้งผมได้เลยว่า "ตั้งค่า Supabase สำเร็จแล้ว" ผมจะช่วยทำขั้นต่อไปครับ
