# models/ticket.py

from datetime import datetime


class Ticket:

    def __init__(
        self,
        title,
        description,
        priority,
        customer_email
    ):

        self.title = title
        self.description = description

        self.priority = priority

        self.customer_email = customer_email

        self.assigned_agent = ""

        self.status = "Open"

        self.created_at = datetime.now()

    def to_dict(self):

        return {

            "title": self.title,

            "description": self.description,

            "priority": self.priority,

            "customer_email": self.customer_email,

            "assigned_agent": self.assigned_agent,

            "status": self.status,

            "created_at": self.created_at

        }