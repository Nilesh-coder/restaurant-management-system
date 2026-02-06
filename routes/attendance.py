from flask import Blueprint, render_template, request, redirect
from datetime import datetime
from models import cursor, db

# Creating a Blueprint
attendance_bp = Blueprint("attendance", __name__)

# Route to mark attendance
@attendance_bp.route('/attendance', methods=['GET','POST'])
def mark_attendance():
    if request.method == 'POST':
        employee_id = int(request.form['employee_id'])

        cursor.execute("SELECT emp_name FROM employees_demo WHERE emp_id = %s", (employee_id,))
        employee_name = cursor.fetchone()
        print(employee_name)
        if employee_name:
            query = "INSERT INTO attendance_demo (employee_id, name, date_time) VALUES (%s, %s, %s)"
            values = (employee_id, employee_name["emp_name"], datetime.now())
            cursor.execute(query, values)
            db.commit()
    
        return redirect('/attendance_records')

@attendance_bp.route('/attendance_records')
def view_attendance():
    cursor.execute("SELECT * FROM attendance_demo ORDER BY date_time DESC")
    records = cursor.fetchall()

    return render_template('attendance.html', records=records)