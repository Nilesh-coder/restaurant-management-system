from flask import Blueprint, render_template

# Creating a Blueprint
menu_bp = Blueprint("menu", __name__)

@menu_bp.route('/menu', methods=['GET', 'POST'])
def menu_page():
    return render_template("menu.html")