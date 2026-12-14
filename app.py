from flask import Flask, render_template_string, request, redirect
import sqlite3

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect('hospital.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS patients
    (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER, disease TEXT, phone TEXT)''')
    conn.execute('''CREATE TABLE IF NOT EXISTS doctors
    (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, specialist TEXT, phone TEXT)''')
    conn.execute('''CREATE TABLE IF NOT EXISTS appointments
    (id INTEGER PRIMARY KEY AUTOINCREMENT, patient_name TEXT, doctor_name TEXT, date TEXT, time TEXT)''')
    conn.commit()
    conn.close()

init_db()

HTML = '''
<!DOCTYPE html><html><head><title>Smart Hospital</title>
<style>body{font-family:Arial;background:#f0f4ff;padding:20px} .box{background:white;padding:20px;border-radius:10px;max-width:800px;margin:auto} input{padding:8px;margin:5px;width:90%} button{background:#2563eb;color:white;padding:10px 20px;border:none;border-radius:5px} table{width:100%;border-collapse:collapse;margin-top:15px} td,th{border:1px solid #ddd;padding:8px} h1{color:#2563eb}</style>
</head><body><div class="box">
<h1>🏥 Smart Hospital Management System</h1>
<h3>Add Patient</h3>
<form method="post" action="/add_patient">
<input name="name" placeholder="Patient Name" required>
<input name="age" placeholder="Age" type="number" required>
<input name="disease" placeholder="Disease" required>
<input name="phone" placeholder="Phone" required>
<button>Add Patient</button></form>
<h3>Add Doctor</h3>
<form method="post" action="/add_doctor">
<input name="name" placeholder="Doctor Name" required>
<input name="specialist" placeholder="Specialist" required>
<input name="phone" placeholder="Phone" required>
<button>Add Doctor</button></form>
<h3>Book Appointment</h3>
<form method="post" action="/add_appointment">
<input name="patient_name" placeholder="Patient Name" required>
<input name="doctor_name" placeholder="Doctor Name" required>
<input name="date" type="date" required>
<input name="time" type="time" required>
<button>Book Appointment</button></form>
<h3>Patients ({{patients|length}})</h3>
<table><tr><th>Name</th><th>Age</th><th>Disease</th><th>Phone</th></tr>
{% for p in patients %}<tr><td>{{p['name']}}</td><td>{{p['age']}}</td><td>{{p['disease']}}</td><td>{{p['phone']}}</td></tr>{% endfor %}</table>
<h3>Doctors ({{doctors|length}})</h3>
<table><tr><th>Name</th><th>Specialist</th><th>Phone</th></tr>
{% for d in doctors %}<tr><td>{{d['name']}}</td><td>{{d['specialist']}}</td><td>{{d['phone']}}</td></tr>{% endfor %}</table>
<h3>Appointments ({{appointments|length}})</h3>
<table><tr><th>Patient</th><th>Doctor</th><th>Date</th><th>Time</th></tr>
{% for a in appointments %}<tr><td>{{a['patient_name']}}</td><td>{{a['doctor_name']}}</td><td>{{a['date']}}</td><td>{{a['time']}}</td></tr>{% endfor %}</table>
</div></body></html>
'''

@app.route('/')
def home():
    conn = get_db()
    patients = conn.execute('SELECT * FROM patients').fetchall()
    doctors = conn.execute('SELECT * FROM doctors').fetchall()
    appointments = conn.execute('SELECT * FROM appointments').fetchall()
    conn.close()
    return render_template_string(HTML, patients=patients, doctors=doctors, appointments=appointments)

@app.route('/add_patient', methods=['POST'])
def add_patient():
    conn = get_db()
    conn.execute('INSERT INTO patients (name,age,disease,phone) VALUES (?,?,?,?)',
    (request.form['name'], request.form['age'], request.form['disease'], request.form['phone']))
    conn.commit(); conn.close()
    return redirect('/')

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    conn = get_db()
    conn.execute('INSERT INTO doctors (name,specialist,phone) VALUES (?,?,?)',
    (request.form['name'], request.form['specialist'], request.form['phone']))
    conn.commit(); conn.close()
    return redirect('/')
@app.route('/add_appointment', methods=['POST'])
def add_appointment():
    conn = get_db()
    conn.execute('INSERT INTO appointments (patient_name,doctor_name,date,time) VALUES (?,?,?,?)',
    (request.form['patient_name'], request.form['doctor_name'], request.form['date'], request.form['time']))
    conn.commit(); conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)