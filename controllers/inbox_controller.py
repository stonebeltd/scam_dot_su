from state.app_state import AppState
from models.mail import Mail
from typing import List


class InboxController:
    @staticmethod
    def get_unanswered_mails() -> List[Mail]:
        return [
            mail for mail in AppState.mails.values() 
            if mail.id not in AppState.answered_mails
        ]
