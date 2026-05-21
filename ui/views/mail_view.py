from controllers.mail_controller import MailController
import flet as ft

class MailView(ft.View):
    def __init__(self, page: ft.Page, mail_id: int):
        super().__init__(route=f"/mail_{mail_id}")
        self.current_page = page
        self.mail_id = mail_id
        
        self.mail = MailController.get_mail(self.current_page, mail_id)

        MAX_ERRORS = 3
        self.error_text = ft.Text(f"Ошибок: {self.current_page.errors} / {MAX_ERRORS}")

        self.controls = [
            ft.Column([
                ft.Text(self.mail.subject, size=22, weight=ft.FontWeight.BOLD),
                ft.Text(self.mail.sender),
            ]),
            ft.Divider(),
            ft.Text(self.mail.body),
            ft.Divider(),
            ft.Row([
                ft.ElevatedButton("Отклонить", on_click=lambda _: self._submit_answer(False)),
                ft.ElevatedButton("Принять", on_click=lambda _: self._submit_answer(True)),
                ft.Container(expand=True),
                ft.ElevatedButton("Назад", on_click=lambda _: self.current_page.go("/")),
            ]),
            self.error_text,
        ]

    def _submit_answer(self, user_accepted: bool):
        MailController.answer_handler(self.current_page, self.mail_id, user_accepted)