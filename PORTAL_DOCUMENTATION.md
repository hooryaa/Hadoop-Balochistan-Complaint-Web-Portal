# Balochistan Complaints Portal - Complete Documentation

## 🎭 Overview

A sophisticated complaint management portal with a modern pastel pink and black gothic aesthetic. Built with Flask backend and responsive HTML/CSS/JavaScript frontend.

---

## 🎨 Design Features

### Color Palette (Soft Gothic Vibe)
- **Primary Pink**: `#ff89b8` - Main accent color
- **Secondary Pink**: `#ff9ec6` - Softer accent
- **Tertiary Pink**: `#ffc1da` - Lightest highlight
- **Deep Black**: `#0d0d0d` - Primary background
- **Charcoal**: `#1a1a1a` - Cards & containers
- **Text White**: `#ffffff` - Headings
- **Light Grey**: `#bfbfbf` - Secondary text

### Typography
- **Headings**: Playfair Display (serif) - elegant gothic contrast
- **Body**: Poppins (sans-serif) - clean modern look

### Visual Effects
- Soft pink glow effects
- Rounded cards with subtle shadows
- Smooth hover animations (lift effect)
- Gradient accents
- Elegant transitions (0.3s ease)

---

## 🔐 Authentication System

### Demo Users (for testing)
```
Email: user1@test.com
Password: password123

Email: user2@test.com
Password: password123

Email: admin@test.com
Password: admin123
```

### Features
- Session-based authentication
- Secure password validation
- Login/logout functionality
- User profile display
- Protected routes (login_required decorator)

---

## 📊 Dashboard Features

### 1. Statistics Cards
- **Total Complaints**: Real-time count from CSV
- **Status Breakdown**: Pending, In Progress, Resolved counts
- **Interactive**: Hover animations with top border glow effect

### 2. Analytics Charts (Chart.js)
- **Status Distribution**: Doughnut chart showing complaint breakdown
- **By Department**: Bar chart of complaints per department
- **By District**: Bar chart of complaints per district
- All charts use pastel pink color scheme
- Responsive and mobile-friendly

### 3. Recent Complaints List
- Shows user's recent complaint submissions
- Color-coded status badges (yellow/blue/green)
- Click to view detailed complaint status
- Scrollable list with custom pink scrollbar

### 4. Header Navigation
- User name display
- Quick access to "New Complaint" button
- Logout button
- Branded logo/title

---

## ➕ New Complaint Submission

### Form Fields
- **District** (dropdown) - Quetta, Turbat, Chaman, Khuzdar, Zhob, Gwadar, Sibi
- **Department** (dropdown) - Water, Health, Education, Electricity, Infrastructure
- **Complaint Type** (text) - Description of complaint issue
- **Description** (textarea, optional) - Additional details

### Workflow
1. Fill out form with complaint details
2. Submit button generates unique Complaint ID
3. Data saved to CSV file
4. Success page shows Complaint ID
5. Redirect to dashboard to track status

### CSV Data Structure
```csv
Complaint_ID, District, Department, Complaint_Type, Status, Date
```

---

## 👁️ Complaint Detail View

### Information Displayed
- Complaint ID
- Current Status (badge with color coding)
- Department
- District
- Complaint Type
- Submission Date

### Timeline Visualization
- Visual timeline showing complaint progression
- Status checkpoints based on complaint status:
  - **Pending**: Shows registration step
  - **In Progress**: Shows registration, review, action steps
  - **Resolved**: Shows all steps completed

### Features
- Professional timeline with visual indicators
- Color-coded progress markers
- Back navigation to dashboard

---

## 🔌 API Endpoints

### GET /api/status
Returns complaint status distribution
```json
{
  "labels": ["In Progress", "Pending", "Resolved"],
  "values": [2035, 1937, 2028]
}
```

### GET /api/departments
Returns complaints by department
```json
{
  "labels": ["Department1", "Department2", ...],
  "values": [count1, count2, ...]
}
```

### GET /api/districts
Returns complaints by district
```json
{
  "labels": ["District1", "District2", ...],
  "values": [count1, count2, ...]
}
```

---

## 📁 Project Structure

```
flask-app/
├── app.py                           # Flask application & routes
├── balochistan_complaints_dataset.csv  # Real complaint data
├── templates/
│   ├── login.html                  # Authentication page
│   ├── dashboard.html              # Main dashboard
│   ├── new_complaint.html          # Complaint submission form
│   └── complaint_detail.html       # Individual complaint view
├── static/
│   └── charts.js                   # (Optional) External JS
└── hadoop_output/
    ├── status.txt
    ├── department.txt
    └── district.txt
```

---

## 🚀 Setup & Running

### Requirements
- Python 3.7+
- Flask
- Python virtual environment (venv)

### Installation

1. **Navigate to project:**
```bash
cd c:\Users\user\balochistan_project\flask-app
```

2. **Activate virtual environment (Windows):**
```bash
.\.venv\Scripts\activate
```

3. **Install Flask (if not already installed):**
```bash
pip install flask
```

4. **Run the application:**
```bash
python app.py
```

5. **Access in browser:**
```
http://127.0.0.1:5000/login
```

---

## 📋 Key Features

### Backend (Flask)
- ✅ User authentication with session management
- ✅ CSV-based data persistence
- ✅ Real-time complaint aggregation
- ✅ RESTful API endpoints
- ✅ Error handling & validation
- ✅ Login-required route protection

### Frontend
- ✅ Responsive design (mobile & desktop)
- ✅ Modern gothic aesthetic
- ✅ Interactive charts (Chart.js)
- ✅ Smooth animations & transitions
- ✅ Color-coded status badges
- ✅ Form validation
- ✅ Professional timeline visualization

### Data Management
- ✅ Real CSV data from balochistan_complaints_dataset.csv
- ✅ Dynamic data aggregation
- ✅ User-specific complaint filtering
- ✅ Date tracking for complaints

---

## 🎯 Workflow

### User Journey
1. **Login** → Authenticate with email/password
2. **Dashboard** → View statistics & recent complaints
3. **Submit** → File new complaint with details
4. **Track** → View complaint status in real-time
5. **Logout** → End session

### Data Flow
```
CSV File
   ↓
Flask Backend (read_all_complaints)
   ↓
API Endpoints / Templates
   ↓
Frontend (Charts, Lists, Forms)
   ↓
User Interface
```

---

## 🔒 Security Notes

### Current Implementation
- Session-based authentication
- Demo credentials for testing
- Protected routes with login_required decorator
- CSRF protection via Flask forms

### Production Recommendations
- Use secure password hashing (werkzeug.security)
- Implement database (SQLite/PostgreSQL)
- Enable HTTPS/SSL
- Add rate limiting
- Implement proper user management system
- Add email verification
- Use environment variables for secrets

---

## 🎨 Customization

### Change Colors
Modify CSS variables in template files:
```css
--primary-pink: #ff89b8;
--deep-black: #0d0d0d;
--text-white: #ffffff;
```

### Add New Districts/Departments
Edit dropdown options in `new_complaint.html`

### Modify Demo Users
Update `DEMO_USERS` dictionary in `app.py`

### Change Chart Types
Edit Chart.js configuration in `dashboard.html`
- Options: bar, doughnut, pie, line, radar, etc.

---

## 🐛 Troubleshooting

### Flask Not Starting
```bash
# Check Python path
python --version

# Reinstall Flask
pip install --upgrade flask

# Check for port conflicts
netstat -ano | findstr :5000
```

### CSV File Not Found
- Ensure `balochistan_complaints_dataset.csv` is in flask-app directory
- Check file encoding (UTF-8)
- Verify CSV headers match code

### Charts Not Rendering
- Check browser console for errors (F12)
- Verify API endpoints are returning data
- Check Chart.js CDN accessibility
- Validate JSON response format

### Login Issues
- Clear browser cookies
- Check session secret key in app.py
- Verify email/password match demo users

---

## 📊 Real Data

The system uses real data from:
**balochistan_complaints_dataset.csv**

Contains 19+ actual complaint records with:
- Complaint ID
- District (Sibi, Turbat, Quetta, Chaman, etc.)
- Department (Water, Health, Education, Electricity, Infrastructure)
- Complaint Type (Shortage, Leakage, Outage, etc.)
- Status (Pending, In Progress, Resolved)
- Date (YYYY-MM-DD format)

---

## ✨ Future Enhancements

- [ ] Database integration (SQLite/PostgreSQL)
- [ ] Email notifications
- [ ] Admin panel for complaint management
- [ ] File upload for supporting documents
- [ ] Advanced search & filtering
- [ ] User profile management
- [ ] Comment/feedback system
- [ ] Multi-language support
- [ ] Mobile app version
- [ ] SMS notifications

---

## 📞 Support

For issues or questions:
1. Check browser console (F12) for errors
2. Review Flask terminal output
3. Verify all files are in correct locations
4. Ensure CSV file is properly formatted
5. Check that ports 5000 is not in use

---

**Created**: April 26, 2026
**Version**: 1.0
**Status**: ✅ Complete & Tested

