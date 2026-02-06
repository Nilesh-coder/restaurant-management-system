from flask import Blueprint, render_template, request, redirect, url_for
from models import cursor, db

# Creating a Blueprint
inventory_bp = Blueprint("inventory", __name__)

# Inventory Management
@inventory_bp.route('/inventory', methods=['GET', 'POST'])
def inventory_page():
    if request.method == 'POST':
        name = request.form['name'].strip().capitalize()
        quantity = int(request.form['quantity'])
        unit = request.form['unit'].strip().capitalize()

        # Check if the item already exists
        cursor.execute("SELECT quantity FROM inventory_demo WHERE item_name = %s", (name,))
        existing_item = cursor.fetchone()

        if existing_item:
            new_quantity = existing_item["quantity"] + quantity
            cursor.execute("UPDATE inventory_demo SET quantity = %s WHERE item_name = %s", (new_quantity, name))
        else:
            cursor.execute("INSERT INTO inventory_demo (item_name, quantity, unit) VALUES (%s, %s, %s)", (name, quantity, unit))

        db.commit()
        return redirect(url_for('inventory.view_inventory'))
    
    return render_template("inventory.html")

# View Inventory Items
@inventory_bp.route('/inventory_list')
def view_inventory():
    cursor.execute("SELECT * FROM inventory_demo")
    stocks = cursor.fetchall()
    return render_template("inventory_list.html", stocks=stocks)

# Use Inventory Items
@inventory_bp.route('/use_inventory', methods=['POST'])
def use_inventory():
    name = request.form['name'].strip().capitalize()
    used_quantity = int(request.form['quantity'])

    # Check if the item exists
    cursor.execute("SELECT quantity FROM inventory_demo WHERE item_name = %s", (name,))
    existing_item = cursor.fetchone()

    if existing_item:
        current_quantity = existing_item["quantity"]
        
        if used_quantity > current_quantity:
            return "Error: Not enough stock available!"

        new_quantity = current_quantity - used_quantity

        if new_quantity > 0:
            cursor.execute("UPDATE inventory_demo SET quantity = %s WHERE item_name = %s", (new_quantity, name))
        else:
            cursor.execute("DELETE FROM inventory_demo WHERE item_name = %s", (name,))  # Remove if zero

        db.commit()
        return redirect(url_for('inventory.view_inventory'))
    else:
        return "Error: Item not found!"
    
# Delete Item by Name (with Confirmation)
@inventory_bp.route('/delete_inventory/<string:name>')
def delete_inventory(name):
    name = name.strip().capitalize()
    cursor.execute("DELETE FROM inventory_demo WHERE item_name = %s", (name,))
    db.commit()
    return redirect(url_for('inventory.view_inventory')) 
