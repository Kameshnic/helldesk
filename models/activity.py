# models/activity.py

from datetime import datetime


class Activity:

    def __init__(
        self,
        ticket_id,
        action,
        performed_by
    ):

        self.ticket_id = ticket_id

        self.action = action

        self.performed_by = performed_by

        self.time = datetime.now()

    def to_dict(self):

        return {

            "ticket_id": self.ticket_id,

            "action": self.action,

            "performed_by": self.performed_by,

            "time": self.time

        }