import os  # Добавляем для работы с переменными окружения
import flet as ft
from router.router import AppRouter
from state.app_state import AppState
from services.mail_service import MailService


def main(page: ft.Page):
    page.title = "scam.su"

    AppState.mail_service = MailService()
    AppState.mails = AppState.mail_service.load_mails()
    AppState.errors = 0
    AppState.opened_mails = set()
    AppState.page = page

    # Не думаем об этом коде :)
    router = AppRouter(page)
    page.on_route_change = router.route_change
    router.route_change(None)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    
    ft.app(
        target=main, 
        view=ft.AppView.WEB_BROWSER,
        host="0.0.0.0",
        port=port
    )