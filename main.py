import os
import asyncio
import flet as ft

from router.router import AppRouter
from state.app_context import AppContext
from ui.loading_view import show_loading_screen


def main(page: ft.Page):
    page.title = "scam.su"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.GREY_900
    page.padding = 0

    async def start_loading():
        await show_loading_screen(page)
        
        page.controls.clear()
        page.padding = 10
        
        ctx = AppContext()
        router = AppRouter(page, ctx)
        page.on_route_change = router.route_change
        page.on_view_pop = router.view_pop
        
        router.route_change(None)
        page.update()
    
    asyncio.create_task(start_loading())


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
        assets_dir="favicon_assets",
    )
