from __future__ import annotations

import flet as ft

from state.app_context import AppContext
from utils.navigation import navigate


class MainController:
    @staticmethod
    def restart(page: ft.Page, ctx: AppContext) -> None:
        ctx.game.reset(ctx.mail_service)
        navigate(page, "/")
