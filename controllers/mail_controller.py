from state.app_state import AppState
from models.mail import Mail
from controllers.main_controller import MainController
from ui.components.popup_antivirus import AntivirusPopup
from ui.components.popup_boss import BossPopup

class MailController:
    @staticmethod
    def get_mail(mail_id: int) -> Mail:
        return AppState.mails[mail_id]
    
    @staticmethod
    def show_popup(event_type: str, text: str, on_close_callback):
        # Принимаем колбэк, который выполнится при закрытии попапа
        def close_popup(e):
            popup.open = False
            AppState.page.update()
            # После того как закрыли окно, вызываем логику перехода
            on_close_callback()

        popup_class = AntivirusPopup if event_type == "antivirus" else BossPopup
        popup = popup_class(text, close_popup)
        
        AppState.page.overlay.append(popup)
        popup.open = True
        AppState.page.update()
    
    @staticmethod
    def answer_handler(mail_id: int, user_answer: bool):
        mail = AppState.mails[mail_id]
        AppState.answered_mails.add(mail_id)
        
        def navigate_after_action():
            if AppState.errors >= AppState.MAX_ERRORS:
                AppState.page.go("/bad_ending")
            elif len(AppState.answered_mails) >= len(AppState.mails):
                AppState.page.go("/good_ending")
            else:
                AppState.page.go("/")

        if mail.right_answer != user_answer:
            AppState.errors += 1
            MailController.show_popup(mail.bad_event.event_type, mail.bad_event.text, navigate_after_action)
        else:
            navigate_after_action()