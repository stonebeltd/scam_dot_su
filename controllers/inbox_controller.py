import flet as ft
from models.mail import Mail
from typing import List


class InboxController:
    @staticmethod
    def get_unanswered_mails(page: ft.Page) -> List[Mail]:
        return [
            mail for mail in page.mails.values() 
            if mail.id not in page.answered_mails
        ]