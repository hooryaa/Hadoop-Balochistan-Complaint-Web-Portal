# 🚀 Quick Start Guide - Balochistan Complaints Portal

## ⚡ Get Started in 3 Steps

### Step 1: Navigate to Project
```bash
cd c:\Users\user\balochistan_project\flask-app
```

### Step 2: Activate Virtual Environment
```bash
# Windows
.\.venv\Scripts\activate
```

### Step 3: Run Flask Server
```bash
python app.py
```

**Server will start at:** `http://127.0.0.1:5000`

---

## 🔑 Login Credentials (Demo)

| Email | Password | Role |
|-------|----------|------|
| user1@test.com | password123 | User |
| user2@test.com | password123 | User |
| admin@test.com | admin123 | Admin |

---

## 🌐 Portal URLs

| Page | URL |
|------|-----|
| Login | http://127.0.0.1:5000/login |
| Dashboard | http://127.0.0.1:5000/dashboard |
| New Complaint | http://127.0.0.1:5000/complaint/new |
| Complaint Details | http://127.0.0.1:5000/complaint/{id} |

---

## 📊 API Endpoints

| Endpoint | Purpose |
|----------|---------|
| GET /api/status | Get complaint status distribution |
| GET /api/departments | Get complaints by department |
| GET /api/districts | Get complaints by district |

**Example Response:**
```json
{
  "labels": ["Pending", "In Progress", "Resolved"],
  "values": [2028, 1937, 2035]
}
```

---

## 🎨 Portal Features

✅ **Sophisticated Gothic Aesthetic**
- Pastel pink (#ff89b8) + Deep black (#0d0d0d)
- Playfair Display (headings) + Poppins (body)
- Soft glow effects, smooth animations

✅ **Authentication**
- Secure login system
- Session management
- Protected routes

✅ **Complaint Management**
- Submit new complaints
- Track complaint status
- View real-time analytics
- Interactive charts (Chart.js)

✅ **Real Data Integration**
- Reads from balochistan_complaints_dataset.csv
- Dynamic aggregation
- Real-time statistics

---

## 📁 Project Files

**Templates** (in `templates/`)
- `login.html` - Authentication page
- `dashboard.html` - Main portal with charts
- `new_complaint.html` - Complaint submission
- `complaint_detail.html` - Complaint tracking

**Backend** (in root)
- `app.py` - Flask application with all routes
- `balochistan_complaints_dataset.csv` - Real complaint data

---

## 🎯 Common Tasks

### View Dashboard
1. Go to http://127.0.0.1:5000/login
2. Login with any demo credentials
3. See real-time complaint statistics

### Submit New Complaint
1. Click "+ New Complaint" button
2. Fill in District, Department, Complaint Type
3. Submit - Get unique Complaint ID
4. Track from dashboard

### View Complaint Status
1. Click any complaint in "Your Recent Complaints"
2. See detailed status with timeline
3. Track progress visually

### Check Charts
1. Dashboard shows 3 interactive charts:
   - Status Distribution (doughnut)
   - By Department (bar)
   - By District (bar)
2. All use pastel pink theme

---

## 🔧 Troubleshooting

**Port 5000 Already in Use?**
```bash
# Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Virtual Environment Not Activating?**
```bash
# Create new venv
python -m venv .venv

# Activate
.\.venv\Scripts\activate

# Install Flask
pip install flask
```

**CSV File Not Found?**
- Ensure `balochistan_complaints_dataset.csv` is in `flask-app/` folder
- File should have columns: Complaint_ID, District, Department, Complaint_Type, Status, Date

**Charts Not Loading?**
- Check browser console (F12)
- Verify API endpoints return data
- Clear browser cache

---

## 📚 Full Documentation

See **PORTAL_DOCUMENTATION.md** for:
- Complete feature list
- Design specifications
- API documentation
- Security considerations
- Database schema
- Future enhancements

---

## ✨ Key Features at a Glance

| Feature | Status |
|---------|--------|
| User Authentication | ✅ Complete |
| Complaint Submission | ✅ Complete |
| Real-time Dashboard | ✅ Complete |
| Interactive Charts | ✅ Complete |
| Complaint Tracking | ✅ Complete |
| Responsive Design | ✅ Complete |
| Modern UI Theme | ✅ Complete |
| Real Data Integration | ✅ Complete |
| API Endpoints | ✅ Complete |

---

## 🎉 You're All Set!

Your Balochistan Complaints Portal is ready to use. Start the server and explore the sophisticated gothic-themed interface with real complaint data.

**Happy Tracking!** 📋✨

