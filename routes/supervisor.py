from flask import Blueprint, render_template, request, redirect, session, flash
from bson.objectid import ObjectId

from database.db import tickets, users, activities

supervisor = Blueprint("supervisor", __name__)


# ----------------------------------
# Supervisor Dashboard
# ----------------------------------
@supervisor.route("/supervisor")
def supervisor_dashboard():

    if "user" not in session:
        return redirect("/login")

    if session["role"] != "Supervisor":
        return redirect("/login")

    all_tickets = list(tickets.find())

    agents = list(users.find({"role": "Agent"}))

    return render_template(
        "supervisor_dashboard.html",
        tickets=all_tickets,
        agents=agents,
        username=session["user"]
    )


# ----------------------------------
# Assign Ticket
# ----------------------------------
@supervisor.route("/assign-ticket/<id>", methods=["POST"])
def assign_ticket(id):

    agent_email = request.form["agent"]

    tickets.update_one(
        {"_id": ObjectId(id)},
        {
            "$set": {
                "assigned_agent": agent_email,
                "status": "In Progress"
            }
        }
    )

    activities.insert_one({

        "ticket_id": id,

        "action": f"Assigned to {agent_email}",

        "performed_by": session["user"]

    })

    flash("Ticket Assigned Successfully")

    return redirect("/supervisor")


# ----------------------------------
# Update Priority
# ----------------------------------
@supervisor.route("/update-priority/<id>", methods=["POST"])
def update_priority(id):

    priority = request.form["priority"]

    tickets.update_one(
        {"_id": ObjectId(id)},
        {
            "$set": {
                "priority": priority
            }
        }
    )

    activities.insert_one({

        "ticket_id": id,

        "action": f"Priority changed to {priority}",

        "performed_by": session["user"]

    })

    flash("Priority Updated Successfully")

    return redirect("/supervisor")


# ----------------------------------
# View Activity History
# ----------------------------------
@supervisor.route("/activities")
def activity_history():

    if "user" not in session:
        return redirect("/login")

    all_activities = list(activities.find())

    return render_template(
        "activities.html",
        activities=all_activities
    )