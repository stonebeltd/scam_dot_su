import flet as ft

class BossPopup(ft.AlertDialog):
    def __init__(self, text: str, on_close):
        super().__init__(
            modal=True,
            title=ft.Text("Начальство"),
            content=ft.Text(text),
            actions=[
                ft.TextButton("Понял", on_click=on_close)
            ],
        )
