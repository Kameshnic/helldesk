from flask import Blueprint, render_template, request, redirect, session, flash
from bson.objectid import ObjectId

from database.db import tickets, activities

customer = Blueprint("customer", __name__)


# ---------------------------------
# Customer Dashboard
# ---------------------------------
@customer.route("/customer")
def customer_dashboard():

    if "user" not in session:
        return redirect("/login")

    if session["role"] != "Customer":
        return redirect("/login")

    my_tickets = list(
        tickets.find(
            {"customer_email": session["email"]}
        )
    )

    return render_template(
        "customer_dashboard.html",
        tickets=my_tickets,
        username=session["user"]
    )


# ---------------------------------
# Create Ticket
# ---------------------------------
@customer.route("/create-ticket", methods=["GET", "POST"])
def create_ticket():

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        title = request.form["title"]

        description = request.form["description"]

        priority = request.form["priority"]

        ticket = {

            "title": title,

            "description": description,

            "priority": priority,

            "customer_email": session["email"],

            "assigned_agent": "",

            "status": "Open"

        }

        result = tickets.insert_one(ticket)

        activities.insert_one({

            "ticket_id": str(result.inserted_id),

            "action": "Ticket Created",

            "performed_by": session["user"]

        })

        flash("Ticket Created Successfully")

        return redirect("/customer")

    return render_template("create_ticket.html")


# ---------------------------------
# View Ticket Details
# ---------------------------------
@customer.route("/ticket/<id>")
def ticket_details(id):

    ticket = tickets.find_one(
        {"_id": ObjectId(id)}
    )

    return render_template(
        "ticket_details.html",
        ticket=ticket
    )


# ---------------------------------
# Delete Ticket
# ---------------------------------
@customer.route("/delete-ticket/<id>")
def delete_ticket(id):

    tickets.delete_one(
        {"_id": ObjectId(id)}
    )

    flash("Ticket Deleted")

    return redirect("/customer")