from flask import Blueprint, render_template, request, redirect, url_for, flash


main = Blueprint("main", __name__)

@main.route("/")
def orders():
    
    return render_template("order_page.html")


@main.route("/orders/create", methods=["POST"])
def create_order():
    return


@main.route("/orders/<order_id>/update", methods=["PUT"])
def update_order():
    return

@main.route("/orders/<order_id>delete", methods=["DELETE"])
def delete_order():
    return