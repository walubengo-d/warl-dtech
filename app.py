from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'hospital_management_secret_key_2024'

# Data file path
DATA_FILE = 'patients.json'

def load_patients():
    """Load patients from JSON file"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        return []
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_patients(patients):
    """Save patients to JSON file"""
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(patients, f, indent=4)
        return True
    except Exception as e:
        print(f"Error saving patients: {e}")
        return False

def generate_patient_id():
    """Generate unique patient ID"""
    patients = load_patients()
    if patients:
        return max(int(p['id']) for p in patients) + 1
    return 1001

@app.route('/')
def index():
    """Home page"""
    patients = load_patients()
    stats = {
        'total_patients': len(patients),
        'today_appointments': len([p for p in patients if p.get('next_appointment') == datetime.now().strftime('%Y-%m-%d')])
    }
    return render_template('index.html', stats=stats)

@app.route('/add_patient', methods=['GET', 'POST'])
def add_patient():
    """Add new patient"""
    if request.method == 'POST':
        try:
            patients = load_patients()
            
            new_patient = {
                'id': generate_patient_id(),
                'name': request.form['name'].strip(),
                'age': int(request.form['age']),
                'gender': request.form['gender'],
                'phone': request.form['phone'].strip(),
                'email': request.form['email'].strip(),
                'address': request.form['address'].strip(),
                'medical_history': request.form['medical_history'].strip(),
                'blood_group': request.form['blood_group'],
                'emergency_contact': request.form['emergency_contact'].strip(),
                'registration_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'next_appointment': request.form['next_appointment']
            }
            
            patients.append(new_patient)
            if save_patients(patients):
                flash('✅ Patient added successfully!', 'success')
            else:
                flash('❌ Error saving patient data!', 'error')
                
            return redirect(url_for('view_patients'))
            
        except Exception as e:
            flash(f'❌ Error adding patient: {str(e)}', 'error')
    
    return render_template('add_patient.html')

@app.route('/view_patients')
def view_patients():
    """View all patients"""
    patients = load_patients()
    # Sort patients by ID in descending order (newest first)
    patients.sort(key=lambda x: x['id'], reverse=True)
    return render_template('view_patients.html', patients=patients)

@app.route('/patient/<int:patient_id>')
def patient_detail(patient_id):
    """View patient details"""
    patients = load_patients()
    patient = next((p for p in patients if p['id'] == patient_id), None)
    
    if patient:
        return render_template('patient_detail.html', patient=patient)
    else:
        flash('❌ Patient not found!', 'error')
        return redirect(url_for('view_patients'))

@app.route('/search_patient', methods=['GET', 'POST'])
def search_patient():
    """Search for patients"""
    patients = []
    search_performed = False
    
    if request.method == 'POST':
        search_term = request.form['search_term'].lower().strip()
        search_performed = True
        all_patients = load_patients()
        
        if search_term:
            patients = [
                p for p in all_patients 
                if (search_term in p['name'].lower() or 
                    search_term in str(p['id']) or 
                    search_term in p['phone'].replace('-', ''))
            ]
    
    return render_template('search_patient.html', patients=patients, search_performed=search_performed)

@app.route('/delete_patient/<int:patient_id>')
def delete_patient(patient_id):
    """Delete patient"""
    try:
        patients = load_patients()
        original_count = len(patients)
        patients = [p for p in patients if p['id'] != patient_id]
        
        if len(patients) < original_count:
            save_patients(patients)
            flash('✅ Patient deleted successfully!', 'success')
        else:
            flash('❌ Patient not found!', 'error')
            
    except Exception as e:
        flash(f'❌ Error deleting patient: {str(e)}', 'error')
    
    return redirect(url_for('view_patients'))

@app.route('/api/patients')
def api_patients():
    """API endpoint to get all patients"""
    patients = load_patients()
    return jsonify(patients)

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    print("🏥 Hospital Management System Starting...")
    print("📊 Loading patient data...")
    patients = load_patients()
    print(f"✅ Loaded {len(patients)} patients")
    print("🌐 Server starting at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    
    app.run(debug=True, host='0.0.0.0', port=5000)