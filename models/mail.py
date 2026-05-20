from models.bad_event import BadEvent

class Mail:
    def __init__(self, 
                 id: int,
                 subject: str,
                 sender: str,
                 body: str,
                 right_answer: bool,
                 bad_event: BadEvent):
        self.id = id
        self.subject = subject
        self.sender = sender
        self.body = body
        self.right_answer = right_answer
        self.bad_event = bad_event
        self.is_read = False
