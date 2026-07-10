from flask import Flask, render_template
from pymongo import MongoClient

# Import Blueprints
from routes.auth import auth
from routes.customer import customer
from routes.agent import agent
from routes.supervisor import supervisor
from routes.ticket import ticket

# Create Flask App
app = Flask(__name__)

# Secret Key
app.secret_key = "helpdesk_secret_key"

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["helpdesk_db"]

# Collections
users = db["users"]
tickets = db["tickets"]
comments = db["comments"]
activities = db["activities"]

# Register Blueprints (ONLY ONCE)
app.register_blueprint(auth)
app.register_blueprint(customer)
app.register_blueprint(agent)
app.register_blueprint(supervisor)
app.register_blueprint(ticket)


# -------------------------------
# Home Page
# -------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# Run Flask
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)