from dataclasses import dataclass

from models.bad_event import BadEvent


@dataclass
class Mail:
    id: int
    subject: str
    sender: str
    body: str
    right_answer: bool
    bad_event: BadEvent
