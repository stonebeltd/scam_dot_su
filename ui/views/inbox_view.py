import flet as ft
from controllers.inbox_controller import InboxController

class InboxView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__(route="/")
        self.current_page = page

        mails = InboxController.get_unanswered_mails(self.current_page)

        items = []
        for m in mails:
            items.append(
                ft.ListTile(
                    title=ft.Text(m.subject),
                    subtitle=ft.Text(m.sender),
                    on_click=lambda e, mid=m.id: self.open_mail(mid),
                )
            )

        MAX_ERRORS = 3  

        self.controls = [
            ft.Text("Входящие", size=24, weight=ft.FontWeight.BOLD),
            ft.Text(f"Ошибок: {self.current_page.errors} / {MAX_ERRORS}"), 
            ft.Divider(),
            ft.Column(items, scroll=ft.ScrollMode.AUTO, expand=True), 
        ]

    def open_mail(self, mail_id: int):
        self.current_page.go(f"/mail_{mail_id}")