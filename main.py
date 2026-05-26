import os

import flet as ft

from router.router import AppRouter
from state.app_context import AppContext


def main(page: ft.Page):
    """
    Точка входа.
    """

    page.title = "scam.su"

    ctx = AppContext()

    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.GREY_900

    router = AppRouter(page, ctx)
    page.on_route_change = router.route_change
    page.on_view_pop = router.view_pop

    router.route_change(None)


if __name__ == "__main__":
    """
    Порт из env.
    Запуск как web сервер.
    """

    port = int(os.getenv("PORT", 8000))

    ft.run(
        main=main,
        view=ft.AppView.WEB_BROWSER,
        host="0.0.0.0",
        port=port,
    )
