from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.models import Order, Category
from extensions import db
from sqlalchemy import or_

main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def orders():
    selected_categories = request.args.getlist("category")
    search_query = request.args.get("search", "").strip()
    page = request.args.get("page", 1, type=int)  # Default to page 1

    
    query = Order.query

    if selected_categories:
        for cat_id in selected_categories:
            query = query.filter(Order.categories.any(Category.id == cat_id))

    if search_query:
        query = query.filter(
                or_(
                    Order.item.ilike(f"%{search_query}%"),
                    Order.price.ilike(f"%{search_query}%")
        ))
        
    orders_list = query.all()
    pagination = query.paginate(page=page, per_page=1, error_out=False)

    all_categories = Category.query.all()
    return render_template(
        "order_page.html",
        orders=pagination.items,
        pagination=pagination, 
        categories=all_categories,
        selected_categories=selected_categories,
        search_query=search_query
    )



@main.route("/orders/create", methods=["GET", "POST"])
def create_order():
    if request.method == "POST":
        item = request.form.get("item", "").strip()
        price = float(request.form.get("price", 0))
        
        category_ids = request.form.getlist("categories")
        
        selected_categories = Category.query.filter(Category.id.in_(category_ids)).all()
        
        if not item or not price:
            flash("All field are required")
            return redirect(url_for("main.orders"))
        try:
            new_order = Order(
                item=item,
                price=price,
                categories=selected_categories
            )
            db.session.add(new_order)
            db.session.commit()
            flash("Successfully added new item")
            return redirect(url_for('main.orders'))
        except:
            flash("Fail to add new item")
            print("internal server error")
            
    return redirect(url_for("main.orders"))


@main.route("/orders/<order_id>/update", methods=["POST"])
def update_order(order_id):
    if request.method == "POST":
        item = request.form.get("item", "").strip()
        price = float(request.form.get("price", 0))
        category_ids = request.form.getlist("categories")
        
        order = Order.query.get_or_404(order_id)
        if not order:
            flash("Order does not exist")
            return redirect(url_for("main.orders"))

        if not item or not price:
            flash("All field are required")
            return redirect(url_for("main.orders"))

        try:
            selected_categories = Category.query.filter(Category.id.in_(category_ids)).all()
            
            order.item = item
            order.price = price
            order.categories = selected_categories
            db.session.commit()
        except:
            db.session.rollback()
            flash("Failed to update order")
            print("Internal Server Error")
    return redirect(url_for("main.orders"))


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


@main.route("/orders/<order_id>/payment", methods=["POST"])
def order_paid(order_id):
    order = Order.query.get_or_404(order_id)
    if not order:
        flash("Order does not exist")
        return redirect(url_for("main.orders"))
    try:      
        order.pay = True
        db.session.commit()
        flash("Successfully paid")
    except:
        print("Internal server Error")
    return jsonify({"message": "Successfully Paid"})
