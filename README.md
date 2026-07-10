# 🎫 Help Desk Ticketing System

<p align="center">
  <img src="https://img.shields.io/badge/Flask-Backend-black?style=for-the-badge&logo=flask">
  <img src="https://img.shields.io/badge/MongoDB-Database-green?style=for-the-badge&logo=mongodb">
  <img src="https://img.shields.io/badge/HTML5-Frontend-orange?style=for-the-badge&logo=html5">
  <img src="https://img.shields.io/badge/CSS3-Styling-blue?style=for-the-badge&logo=css3">
  <img src="https://img.shields.io/badge/JavaScript-Vanilla-yellow?style=for-the-badge&logo=javascript">
</p>

<p align="center">
A web-based Help Desk Ticketing System developed using <b>Flask</b>, <b>MongoDB</b>, <b>HTML</b>, <b>CSS</b>, and <b>JavaScript</b>. The system enables customers to create support tickets, supervisors to assign them to agents, and agents to resolve issues efficiently through a centralized platform.
</p>

---

# 🌐 Live Demo

### 🚀 Application

**https://helldesk.vercel.app/**

---

# 📖 Project Overview

The **Help Desk Ticketing System** is designed to simplify customer support management by providing a centralized platform for reporting, tracking, assigning, and resolving support requests.

The application supports **three different user roles**:

- 👤 Customer
- 🧑‍💻 Agent
- 👨‍💼 Supervisor

Each user has different permissions and responsibilities within the system.

---

# ✨ Features

## Authentication

- User Registration
- Secure Login
- Password Hashing
- Session Management
- Logout

---

## Customer

- Create Support Tickets
- View Personal Tickets
- Track Ticket Status
- View Ticket Details
- Delete Tickets
- Add Comments

---

## Agent

- View Assigned Tickets
- Update Ticket Status
- View Ticket Details
- Add Comments
- Resolve Customer Issues

---

## Supervisor

- View All Tickets
- Assign Tickets to Agents
- Update Ticket Priority
- Monitor Activity History
- Track Overall Ticket Progress

---

## Ticket Management

- Create Ticket
- View Ticket
- Update Ticket Status
- Close Ticket
- Reopen Ticket
- Delete Ticket
- Ticket Comments
- Activity History

---

# 🛠 Technology Stack

| Layer | Technology |
|---------|------------|
| Frontend | HTML5 |
| Styling | CSS3 |
| Client Side | JavaScript |
| Backend | Python Flask |
| Database | MongoDB |
| Database Tool | MongoDB Compass |
| IDE | Visual Studio Code |

---

# 📂 Project Structure

```text
ass1micro/

│
├── app.py
├── config.py
├── requirements.txt
│
├── database/
│   └── db.py
│
├── models/
│   ├── user.py
│   ├── ticket.py
│   ├── comment.py
│   └── activity.py
│
├── routes/
│   ├── auth.py
│   ├── customer.py
│   ├── agent.py
│   ├── supervisor.py
│   └── ticket.py
│
├── templates/
│   ├── base.html
│   ├── navbar.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── customer_dashboard.html
│   ├── agent_dashboard.html
│   ├── supervisor_dashboard.html
│   ├── create_ticket.html
│   └── ticket_details.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── images/
│
└── README.md
```

---

# ⚙️ System Architecture

```
                User
                  │
                  ▼
      HTML + CSS + JavaScript
                  │
                  ▼
          Flask Application
                  │
                  ▼
          Business Logic
                  │
                  ▼
             MongoDB Database
```

---

# 🔄 Application Workflow

```
Customer Login
      │
      ▼
Create Ticket
      │
      ▼
Ticket Stored in MongoDB
      │
      ▼
Supervisor Reviews Ticket
      │
      ▼
Assign Ticket to Agent
      │
      ▼
Agent Works on Ticket
      │
      ▼
Update Ticket Status
      │
      ▼
Customer Reviews Solution
      │
      ▼
Ticket Closed
```

---

# 🗂 Database Collections

## users

```json
{
  "_id": "...",
  "name": "Kamesh",
  "email": "kamesh@gmail.com",
  "password": "...",
  "role": "Customer"
}
```

---

## tickets

```json
{
  "_id": "...",
  "title": "Laptop not charging",
  "description": "Battery remains at 5%",
  "priority": "High",
  "status": "Open",
  "customer_email": "kamesh@gmail.com",
  "assigned_agent": ""
}
```

---

## comments

```json
{
  "_id": "...",
  "ticket_id": "...",
  "user": "Agent",
  "message": "Please restart the system."
}
```

---

## activities

```json
{
  "_id": "...",
  "ticket_id": "...",
  "action": "Ticket Assigned",
  "performed_by": "Supervisor"
}
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone <repository-url>
```

---

## Navigate to Project

```bash
cd ass1micro
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Start MongoDB Server

Make sure MongoDB Community Server is running before starting the Flask application. :contentReference[oaicite:0]{index=0}

---

## Run Flask

```bash
python app.py
```

---

Open your browser:

```
http://127.0.0.1:5000
```

---

# 👥 User Roles

| Role | Permissions |
|--------|------------|
| Customer | Register, Login, Create Tickets, View Tickets, Delete Tickets |
| Agent | Login, View Assigned Tickets, Update Status, Add Comments |
| Supervisor | View All Tickets, Assign Tickets, Update Priority, Monitor Activities |

---

# 📸 Application Modules

- Home Page
- Registration
- Login
- Customer Dashboard
- Agent Dashboard
- Supervisor Dashboard
- Ticket Creation
- Ticket Details
- Activity History

---

# 🔒 Security Features

- Password Hashing
- Session-Based Authentication
- Role-Based Authorization
- Protected Routes

---

# 🎯 Future Enhancements

- Email Notifications
- SMS Alerts
- File Attachments
- Ticket Search & Filtering
- Dashboard Analytics
- AI-Based Ticket Classification
- Automatic Ticket Assignment
- PDF Report Generation
- Dark Mode
- REST API Integration

---

# 👨‍💻 Team Members

| Name | Register Number |
|------|-----------------|
| **Kamesh S** | **3122237001021** |
| **Gunal S** | **3122237001014** |
| **Dinesh R** | **3122237001012** |

---

# 📚 References

- Flask Documentation: :contentReference[oaicite:1]{index=1}
- MongoDB Documentation: :contentReference[oaicite:2]{index=2}
- PyMongo Documentation: :contentReference[oaicite:3]{index=3}

---

# ⭐ Project Status

✅ Completed

---

<p align="center">
Made with ❤️ using Flask, MongoDB, HTML, CSS and JavaScript.
</p>
