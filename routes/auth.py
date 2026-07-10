from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

from database.db import users

auth = Blueprint("auth", __name__)


# -------------------------------
# Register
# -------------------------------
@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        role = request.form["role"]

        existing_user = users.find_one({"email": email})

        if existing_user:
            flash("Email already exists")
            return redirect(url_for("auth.register"))

        hashed_password = generate_password_hash(password)

        users.insert_one({

            "name": name,

            "email": email,

            "password": hashed_password,

            "role": role

        })

        flash("Registration Successful")

        return redirect(url_for("auth.login"))

    return render_template("register.html")


# -------------------------------
# Login
# -------------------------------
@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        user = users.find_one({"email": email})

        if user:

            if check_password_hash(user["password"], password):

                session["user"] = user["name"]
                session["email"] = user["email"]
                session["role"] = user["role"]

                if user["role"] == "Customer":
                    return redirect("/customer")

                elif user["role"] == "Agent":
                    return redirect("/agent")

                elif user["role"] == "Supervisor":
                    return redirect("/supervisor")

        flash("Invalid Email or Password")

    return render_template("login.html")


# -------------------------------
# Logout
# -------------------------------
@auth.route("/logout")
def logout():

    session.clear()

    return redirect("/")