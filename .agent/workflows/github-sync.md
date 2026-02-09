---
description: skill สำหรับจัดการการ Sync ข้อมูลกับ GitHub อัตโนมัติ
---

# GitHub Sync Skill

## ขั้นตอนการทำงาน

1. **ตรวจสอบสถานะ Git**
// turbo

```powershell
git status
```

1. **Add และ Commit**
// turbo

```powershell
git add .
git commit -m "Update: sync changes"
```

1. **Push ไปยัง GitHub**
// turbo

```powershell
git push origin main
```
