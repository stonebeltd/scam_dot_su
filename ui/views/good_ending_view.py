import flet as ft
from controllers.main_controller import MainController


class GoodEndingView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__(route="/good_ending")
        self.current_page = page

        self.controls = [
            ft.Text("Поздравляем!", size=28, weight=ft.FontWeight.BOLD),
            ft.Text(
                f"Вы разобрали все письма с {self.current_page.errors} ошибками.",
                size=18,
            ),
            ft.Text("Министерство информации ждет вас!"),
            ft.ElevatedButton("Играть снова", on_click=lambda e: MainController.restart(self.current_page)),
        ]