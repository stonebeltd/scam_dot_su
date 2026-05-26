import flet as ft

from ui.theme import ERROR_COLOR, PRIMARY_COLOR, SURFACE_COLOR


class AntivirusPopup(ft.AlertDialog):
    def __init__(self, text: str, on_close):
        super().__init__(
            modal=True,
            title=ft.Row(
                [
                    ft.Icon(ft.Icons.SHIELD, color=ERROR_COLOR),
                    ft.Text(
                        "Антивирус", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE
                    ),
                ],
                spacing=10,
            ),
            content=ft.Text(text, color=ft.Colors.WHITE, width=400, size=18),
            actions=[
                ft.TextButton(
                    "OK", on_click=on_close, style=ft.ButtonStyle(color=PRIMARY_COLOR)
                )
            ],
            bgcolor=SURFACE_COLOR,
            shape=ft.RoundedRectangleBorder(radius=12),
            actions_alignment=ft.MainAxisAlignment.END,
        )
