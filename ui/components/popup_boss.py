import flet as ft

from ui.theme import PRIMARY_COLOR, SURFACE_COLOR


class BossPopup(ft.AlertDialog):
    def __init__(self, text: str, on_close):
        super().__init__(
            modal=True,
            title=ft.Row(
                [
                    ft.Icon(ft.Icons.MESSAGE, color=PRIMARY_COLOR),
                    ft.Text(
                        "Новое сообщение",
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE,
                    ),
                ],
                spacing=10,
            ),
            content=ft.Text(text, color=ft.Colors.WHITE, width=400, size=18),
            actions=[
                ft.TextButton(
                    "Понял",
                    on_click=on_close,
                    style=ft.ButtonStyle(color=PRIMARY_COLOR),
                )
            ],
            bgcolor=SURFACE_COLOR,
            shape=ft.RoundedRectangleBorder(radius=12),
            actions_alignment=ft.MainAxisAlignment.END,
        )
