import os
import flet as ft
from router.router import AppRouter
from services.mail_service import MailService


def main(page: ft.Page):
    """
    Точка входа
    """

    page.title = "scam.su"

    page.mail_service = MailService()
    page.mails = page.mail_service.load_mails()
    page.errors = 0
    page.answered_mails = set()
    page.MAX_ERRORS = 3

    router = AppRouter(page)
    page.on_route_change = router.route_change
    router.route_change(None)


if __name__ == "__main__":
    """
    Порт из env
    Запуск как web сервер
    """

    port = int(os.getenv("PORT", 8000))
    
    ft.app(
        target=main, 
        view=ft.AppView.WEB_BROWSER,
        host="0.0.0.0",
        port=port
    )