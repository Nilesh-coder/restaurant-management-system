from flask import Blueprint, request,redirect, render_template, url_for
from models import cursor, db

reservation_bp = Blueprint("reservation", __name__)

# Table Reservation
@reservation_bp.route('/reserve_table', methods=["GET","POST"])
def reservation_page(): 
    if request.method == 'POST':
        customer_id=int(request.form.get('customer_id'))
        table_number=int(request.form.get('table_number'))
        guests=int(request.form.get('number_of_guests'))
        date=request.form.get('date')
        time=request.form.get('time')
        cursor.execute("INSERT INTO reservations_demo (customer_id, table_number, guests, reservation_date, reservation_time) VALUES (%s, %s, %s, %s, %s)", (customer_id, table_number, guests, date, time))
        db.commit()
        return redirect(url_for('reservation.show_reserved_tables'))
    return render_template("reservation.html")

@reservation_bp.route('/tables_reserved')
def show_reserved_tables():
    cursor.execute("SELECT * FROM reservations_demo")
    reservations = cursor.fetchall()
    return render_template("reserved_tables.html", reservations=reservations)