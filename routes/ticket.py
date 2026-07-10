from flask import Blueprint, render_template, request, redirect, session, flash
from bson.objectid import ObjectId

from database.db import tickets, comments, activities

ticket = Blueprint("ticket", __name__)


# ---------------------------------
# View Ticket Details
# ---------------------------------
@ticket.route("/ticket/<ticket_id>")
def view_ticket(ticket_id):

    if "user" not in session:
        return redirect("/login")

    ticket_data = tickets.find_one(
        {"_id": ObjectId(ticket_id)}
    )

    ticket_comments = list(
        comments.find(
            {"ticket_id": ticket_id}
        )
    )

    return render_template(
        "ticket_details.html",
        ticket=ticket_data,
        comments=ticket_comments
    )


# ---------------------------------
# Add Comment
# ---------------------------------
@ticket.route("/ticket/<ticket_id>/comment", methods=["POST"])
def add_comment(ticket_id):

    if "user" not in session:
        return redirect("/login")

    message = request.form["message"]

    comments.insert_one({

        "ticket_id": ticket_id,

        "user": session["user"],

        "message": message

    })

    activities.insert_one({

        "ticket_id": ticket_id,

        "action": "Added Comment",

        "performed_by": session["user"]

    })

    flash("Comment Added Successfully")

    return redirect(f"/ticket/{ticket_id}")


# ---------------------------------
# Close Ticket
# ---------------------------------
@ticket.route("/ticket/<ticket_id>/close")
def close_ticket(ticket_id):

    if "user" not in session:
        return redirect("/login")

    tickets.update_one(

        {"_id": ObjectId(ticket_id)},

        {

            "$set": {

                "status": "Closed"

            }

        }

    )

    activities.insert_one({

        "ticket_id": ticket_id,

        "action": "Ticket Closed",

        "performed_by": session["user"]

    })

    flash("Ticket Closed Successfully")

    return redirect(f"/ticket/{ticket_id}")


# ---------------------------------
# Reopen Ticket
# ---------------------------------
@ticket.route("/ticket/<ticket_id>/reopen")
def reopen_ticket(ticket_id):

    if "user" not in session:
        return redirect("/login")

    tickets.update_one(

        {"_id": ObjectId(ticket_id)},

        {

            "$set": {

                "status": "Open"

            }

        }

    )

    activities.insert_one({

        "ticket_id": ticket_id,

        "action": "Ticket Reopened",

        "performed_by": session["user"]

    })

    flash("Ticket Reopened Successfully")

    return redirect(f"/ticket/{ticket_id}")


# ---------------------------------
# Delete Ticket
# ---------------------------------
@ticket.route("/ticket/<ticket_id>/delete")
def delete_ticket(ticket_id):

    if "user" not in session:
        return redirect("/login")

    if session["role"] != "Supervisor":
        flash("Only Supervisor can delete tickets.")
        return redirect("/")

    tickets.delete_one(
        {"_id": ObjectId(ticket_id)}
    )

    comments.delete_many(
        {"ticket_id": ticket_id}
    )

    activities.delete_many(
        {"ticket_id": ticket_id}
    )

    flash("Ticket Deleted Successfully")

    return redirect("/supervisor")