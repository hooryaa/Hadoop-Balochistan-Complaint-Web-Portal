from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import os
import csv
import random
import datetime
from collections import Counter
from functools import wraps

app = Flask(__name__)
app.secret_key = 'balochistan_complaint_portal_secret_2026'

CSV_FILE = "balochistan_complaints_dataset.csv"
BASE_PATH = "hadoop_output"

# Sample users for demo (in production, use proper database)
DEMO_USERS = {
    'user1@test.com': {'password': 'password123', 'name': 'Hooria Amir'},
    'user2@test.com': {'password': 'password123', 'name': 'Iqra Iqbal'},
    'admin@test.com': {'password': 'admin123', 'name': 'Admin User'}
}

def read_data(file_path):
    """Read data from tab-separated file"""
    data = {}
    try:
        with open(file_path, 'r') as f:
            for line in f:
                key, value = line.strip().split('\t')
                data[key] = int(value)
    except:
        pass
    return data

def read_all_complaints():
    """Read all complaints from CSV"""
    complaints = []
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row:
                    complaints.append(row)
    except Exception as e:
        print(f"Error reading CSV: {e}")
    return complaints

def get_complaint_by_id(complaint_id):
    """Get single complaint by ID"""
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row and row.get('Complaint_ID') == str(complaint_id):
                    return row
    except Exception as e:
        print(f"Error reading complaint: {e}")
    return None

def get_user_complaints(user_email):
    """Get complaints submitted by user (simple simulation)"""
    # In a real app, you'd store user_id with each complaint
    # For demo, we'll return a filtered subset based on email
    all_complaints = read_all_complaints()
    # Return first few complaints as user's complaints
    user_complaint_count = len(DEMO_USERS)
    user_index = list(DEMO_USERS.keys()).index(user_email) if user_email in DEMO_USERS else 0
    start_idx = user_index * (len(all_complaints) // len(DEMO_USERS))
    end_idx = start_idx + (len(all_complaints) // len(DEMO_USERS))
    return all_complaints[start_idx:end_idx]

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_email' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator to check if user is admin"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_email' not in session or session.get('user_email') != 'admin@test.com':
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

def is_admin(user_email):
    """Check if user is admin"""
    return user_email == 'admin@test.com'

def update_complaint_status(complaint_id, new_status):
    """Update complaint status in CSV"""
    try:
        all_complaints = read_all_complaints()
        for complaint in all_complaints:
            if complaint.get('Complaint_ID') == str(complaint_id):
                complaint['Status'] = new_status
        
        # Write back to CSV
        with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['Complaint_ID', 'District', 'Department', 'Complaint_Type', 'Status', 'Date'])
            writer.writeheader()
            writer.writerows(all_complaints)
        return True
    except Exception as e:
        print(f"Error updating complaint: {e}")
        return False

# ============ ROUTES ============

@app.route('/')
def index():
    """Landing page"""
    if 'user_email' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        email = request.form.get('email', '').lower()
        password = request.form.get('password', '')
        
        if email in DEMO_USERS and DEMO_USERS[email]['password'] == password:
            session['user_email'] = email
            session['user_name'] = DEMO_USERS[email]['name']
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error='Invalid email or password')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard - shows complaint status overview"""
    user_email = session.get('user_email')
    user_name = session.get('user_name', 'User')
    
    # Get aggregated data
    all_complaints = read_all_complaints()
    status_count = Counter(c.get('Status', 'Unknown') for c in all_complaints if c)
    department_count = Counter(c.get('Department', 'Unknown') for c in all_complaints if c)
    district_count = Counter(c.get('District', 'Unknown') for c in all_complaints if c)
    
    # Get user's complaints
    user_complaints = get_user_complaints(user_email)
    
    return render_template('dashboard.html',
                         user_name=user_name,
                         user_complaints=user_complaints,
                         total_complaints=len(all_complaints),
                         status_count=dict(status_count),
                         department_count=dict(department_count),
                         district_count=dict(district_count))

@app.route('/complaint/new', methods=['GET', 'POST'])
@login_required
def new_complaint():
    """Submit a new complaint"""
    user_email = session.get('user_email')
    user_name = session.get('user_name', 'User')
    
    if request.method == 'POST':
        # Generate complaint ID
        complaint_id = random.randint(10000, 99999)
        
        # Get form data
        district = request.form.get('district', 'Quetta')
        department = request.form.get('department', 'Water')
        complaint_type = request.form.get('complaint_type', 'General Complaint')
        
        # Add to CSV
        try:
            with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    complaint_id,
                    district,
                    department,
                    complaint_type,
                    "Pending",
                    datetime.date.today().strftime("%Y-%m-%d")
                ])
            
            return render_template('new_complaint.html',
                                 user_name=user_name,
                                 success=True,
                                 complaint_id=complaint_id)
        except Exception as e:
            print(f"Error submitting complaint: {e}")
            return render_template('new_complaint.html',
                                 user_name=user_name,
                                 error='Failed to submit complaint')
    
    return render_template('new_complaint.html', user_name=user_name)

@app.route('/complaint/<complaint_id>')
@login_required
def view_complaint(complaint_id):
    """View detailed complaint status"""
    user_name = session.get('user_name', 'User')
    user_email = session.get('user_email')
    complaint = get_complaint_by_id(complaint_id)
    
    if not complaint:
        return render_template('complaint_detail.html',
                             user_name=user_name,
                             error='Complaint not found',
                             is_admin=is_admin(user_email))
    
    return render_template('complaint_detail.html',
                         user_name=user_name,
                         complaint=complaint,
                         is_admin=is_admin(user_email))

@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    """Admin panel - view all complaints"""
    user_name = session.get('user_name', 'User')
    all_complaints = read_all_complaints()
    
    # Get statistics
    status_count = Counter(c.get('Status', 'Unknown') for c in all_complaints if c)
    department_count = Counter(c.get('Department', 'Unknown') for c in all_complaints if c)
    
    return render_template('admin_dashboard.html',
                         user_name=user_name,
                         all_complaints=all_complaints,
                         total_complaints=len(all_complaints),
                         status_count=dict(status_count),
                         department_count=dict(department_count))

@app.route('/admin/update-status/<complaint_id>/<new_status>', methods=['POST'])
@admin_required
def update_status(complaint_id, new_status):
    """Update complaint status (admin only)"""
    valid_statuses = ['Pending', 'In Progress', 'Resolved']
    
    if new_status not in valid_statuses:
        return jsonify({'error': 'Invalid status'}), 400
    
    if update_complaint_status(complaint_id, new_status):
        return jsonify({'success': True, 'message': f'Status updated to {new_status}'})
    else:
        return jsonify({'error': 'Failed to update status'}), 500

@app.route('/api/status')
def api_status():
    """API endpoint - complaint status statistics"""
    all_complaints = read_all_complaints()
    status_count = Counter(c.get('Status', 'Unknown') for c in all_complaints if c)
    
    labels = sorted(status_count.keys())
    values = [status_count[label] for label in labels]
    
    return jsonify({
        "labels": labels,
        "values": values
    })

@app.route('/api/departments')
def api_departments():
    """API endpoint - complaints by department"""
    all_complaints = read_all_complaints()
    dept_count = Counter(c.get('Department', 'Unknown') for c in all_complaints if c)
    
    labels = sorted(dept_count.keys())
    values = [dept_count[label] for label in labels]
    
    return jsonify({
        "labels": labels,
        "values": values
    })

@app.route('/api/districts')
def api_districts():
    """API endpoint - complaints by district"""
    all_complaints = read_all_complaints()
    dist_count = Counter(c.get('District', 'Unknown') for c in all_complaints if c)
    
    labels = sorted(dist_count.keys())
    values = [dist_count[label] for label in labels]
    
    return jsonify({
        "labels": labels,
        "values": values
    })

if __name__ == "__main__":
    app.run(debug=True)
