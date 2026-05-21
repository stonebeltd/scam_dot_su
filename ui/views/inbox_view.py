import flet as ft
from controllers.inbox_controller import InboxController
from state.app_state import AppState


class InboxView(ft.View):
    def __init__(self):
        super().__init__(route="/")

        mails = InboxController.get_unanswered_mails()

        items = []
        for m in mails:
            items.append(
                ft.ListTile(
                    title=ft.Text(m.subject),
                    subtitle=ft.Text(m.sender),
                    on_click=lambda e, mid=m.id: self.open_mail(mid),
                )
            )

        self.controls = [
            ft.Text("Входящие", size=24, weight=ft.FontWeight.BOLD),
            ft.Text(f"Ошибок: {AppState.errors} / {AppState.MAX_ERRORS}"), 
            ft.Divider(),
            # expand=True заставит колонку занять всё доступное место и активирует скролл
            ft.Column(items, scroll=ft.ScrollMode.AUTO, expand=True), 
        ]

    def open_mail(self, mail_id: int):
        AppState.page.go(f"/mail_{mail_id}")