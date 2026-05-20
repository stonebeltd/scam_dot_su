import flet as ft

class AntivirusPopup(ft.AlertDialog):
    def __init__(self, text: str, on_close):
        super().__init__(
            modal=True,
            title=ft.Text("Антивирус"),
            content=ft.Text(text),
            actions=[
                ft.TextButton("OK", on_click=on_close)
            ],
        )
