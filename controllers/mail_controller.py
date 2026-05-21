import flet as ft
from models.mail import Mail
from ui.components.popup_antivirus import AntivirusPopup
from ui.components.popup_boss import BossPopup


class MailController:
    @staticmethod
    def get_mail(page: ft.Page, mail_id: int) -> Mail:
        return page.mails[mail_id]
    
    @staticmethod
    def show_popup(page: ft.Page, event_type: str, text: str, on_close_callback):
        def close_popup(e):
            popup.open = False
            page.update()
            on_close_callback()

        popup_class = AntivirusPopup if event_type == "antivirus" else BossPopup
        popup = popup_class(text, close_popup)
        
        page.overlay.append(popup)
        popup.open = True
        page.update()
    
    @staticmethod
    def answer_handler(page: ft.Page, mail_id: int, user_answer: bool):
        mail = page.mails[mail_id]
        page.answered_mails.add(mail_id)
        
        MAX_ERRORS = 3

        def navigate_after_action():
            if page.errors >= MAX_ERRORS:
                page.go("/bad_ending")
            elif len(page.answered_mails) >= len(page.mails):
                page.go("/good_ending")
            else:
                page.go("/")

        if mail.right_answer != user_answer:
            page.errors += 1
        
            MailController.show_popup(
                page, 
                mail.bad_event.event_type, 
                mail.bad_event.text, 
                navigate_after_action
            )
        else:
            navigate_after_action()