from flask import Blueprint, render_template, request, redirect, session, flash
from bson.objectid import ObjectId

from database.db import tickets, activities

agent = Blueprint("agent", __name__)


# ----------------------------------
# Agent Dashboard
# ----------------------------------
@agent.route("/agent")
def agent_dashboard():

    if "user" not in session:
        return redirect("/login")

    if session["role"] != "Agent":
        return redirect("/login")

    assigned_tickets = list(
        tickets.find(
            {"assigned_agent": session["email"]}
        )
    )

    return render_template(
        "agent_dashboard.html",
        tickets=assigned_tickets,
        username=session["user"]
    )


# ----------------------------------
# View Ticket
# ----------------------------------
@agent.route("/agent/ticket/<id>")
def view_ticket(id):

    ticket = tickets.find_one(
        {"_id": ObjectId(id)}
    )

    return render_template(
        "ticket_details.html",
        ticket=ticket
    )


# ----------------------------------
# Update Ticket Status
# ----------------------------------
@agent.route("/update-status/<id>", methods=["POST"])
def update_status(id):

    status = request.form["status"]

    tickets.update_one(
        {"_id": ObjectId(id)},
        {
            "$set": {
                "status": status
            }
        }
    )

    activities.insert_one({

        "ticket_id": id,

        "action": f"Status changed to {status}",

        "performed_by": session["user"]

    })

    flash("Status Updated Successfully")

    return redirect("/agent")


# ----------------------------------
# Assign Ticket to Yourself
# (Optional Feature)
# ----------------------------------
@agent.route("/take-ticket/<id>")
def take_ticket(id):

    tickets.update_one(

        {"_id": ObjectId(id)},

        {

            "$set": {

                "assigned_agent": session["email"]

            }

        }

    )

    flash("Ticket Assigned Successfully")

    return redirect("/agent")