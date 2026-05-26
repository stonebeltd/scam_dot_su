from __future__ import annotations

import flet as ft


def navigate(page: ft.Page, route: str) -> None:
    """Переход по маршруту с fallback для разных версий Flet."""

    page_go = getattr(page, "navigate", None) or getattr(page, "go")
    page_go(route)
