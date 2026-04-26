# 🐧 WSL Startup Guide - Balochistan Portal

## Quick Start (Every Time)

### 1️⃣ Open WSL Terminal
```bash
wsl
```

### 2️⃣ Navigate to Project
```bash
cd /mnt/c/Users/user/balochistan_project
```
python3 -m venv venv
```

### 3️⃣ Activate Virtual Environment
```bash
source venv/bin/activate
```

### 4️⃣ Run Flask
```bash
python app.py
```

**Server runs on:** `http://127.0.0.1:5000`

---

## 📌 One-Liner (Copy & Paste)
```bash
cd /mnt/c/Users/user/balochistan_project/flask-app && source venv/bin/activate && python app.py
```

---

## 🔑 Login Instantly
```
Email: user1@test.com
Password: password123
```

---

## 🛑 Stop Server
Press `Ctrl + C` in WSL terminal

---

## 📝 Make a Startup Script

Create file `start.sh`:
```bash
#!/bin/bash
cd /mnt/c/Users/user/balochistan_project/flask-app
source .venv/bin/activate
python app.py
```

Run with:
```bash
bash start.sh
```

---

## ⚡ PowerShell Alternative (if WSL not available)
```powershell
cd c:\Users\user\balochistan_project\flask-app
.\.venv\Scripts\activate
python app.py
```

