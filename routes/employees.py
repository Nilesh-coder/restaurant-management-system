from flask import Blueprint, render_template, request, redirect, url_for
from models import cursor, db

# Creating a Blueprint
employees_bp = Blueprint("employees", __name__)

@employees_bp.route('/employees', methods=['GET', 'POST'])
def employee_page():
    if request.method == 'POST':
        name = request.form['name'].strip().capitalize()
        role = request.form['role'].strip().capitalize()
        salary = request.form['salary'].strip()
        phone = request.form['phone'].strip()
        address = request.form['address'].strip().capitalize()
        cursor.execute("INSERT INTO employees_demo (emp_name, emp_role, emp_salary, emp_phone, emp_address) VALUES (%s, %s, %s, %s, %s)", (name, role, salary, phone, address))
        db.commit()
        return redirect(url_for('employees.show_reg_employees'))
    
    return render_template("employee.html")

# Delete Item by Name (with Confirmation)
@employees_bp.route('/remove_employee/<string:name>')
def remove_employee(name):
    name = name.strip().capitalize()
    cursor.execute("DELETE FROM employees_demo WHERE emp_name = %s", (name,))
    db.commit()
    return redirect(url_for('employees.show_reg_employees'))

@employees_bp.route('/employee_list')
def show_reg_employees():
    cursor.execute("SELECT * FROM employees_demo")
    reg_employees = cursor.fetchall()
    return render_template("employee_list.html", reg_employees=reg_employees)


