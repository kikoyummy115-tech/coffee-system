from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.models import Order
from extensions import db

main = Blueprint("main", __name__)

@main.route("/")
def orders():    
    orders = Order.query.all()
    return render_template("order_page.html", orders=orders)


@main.route("/orders/create", methods=["POST"])
def create_order():
    if request.method == "POST":
        item = request.form.get("item", "").strip()
        price = float(request.form.get("price", 0))
        
        if not item or not price:
            flash("All field are required")
            return redirect(url_for("main.orders"))
        try:
            new_order = Order(item=item, price=price)
            db.session.add(new_order)
            db.session.commit()
            flash("Successfully added new item")
            return redirect(url_for('main.orders'))
        except:
            flash("Fail to add new item")
            print("internal server error")
    return redirect(url_for("main.orders"))


@main.route("/orders/<order_id>/update", methods=["PUT"])
def update_order():
    return

@main.route("/orders/<order_id>/delete", methods=["DELETE"])
def delete_order(order_id):
    order = Order.query.get_or_404(order_id)
    if not order:
        flash("Order does not exist")
        return redirect(url_for("main.orders"))
    
    try:
        db.session.delete(order)
        db.session.commit()
        flash("Deleted")
    except:
        flash("Error deleting order")
        print("internal server error")
    return jsonify({"message":"Successfully Deleled"})