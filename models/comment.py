# models/comment.py

from datetime import datetime


class Comment:

    def __init__(
        self,
        ticket_id,
        user,
        message
    ):

        self.ticket_id = ticket_id

        self.user = user

        self.message = message

        self.created_at = datetime.now()

    def to_dict(self):

        return {

            "ticket_id": self.ticket_id,

            "user": self.user,

            "message": self.message,

            "created_at": self.created_at

        }