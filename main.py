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

    # лучше не думай об этом коде
    router = AppRouter(page)
    page.on_route_change = router.route_change
    page.on_view_pop
    router.route_change(None)

ft.run(main)
