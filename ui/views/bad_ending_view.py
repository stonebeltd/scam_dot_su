import flet as ft
from controllers.main_controller import MainController


class BadEndingView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__(route="/bad_ending")
        self.current_page = page

        self.controls = [
            ft.Text("ВЫ ПРОИГРАЛИ", size=28, weight=ft.FontWeight.BOLD),
            ft.Text(
                f"Вы допустили {self.current_page.errors} ошибок. "
                "Вы пока не готовы к реальному собеседованию в министерство информации",
                size=18,
            ),
            ft.Text("Но это всего лишь тренажёр - попробуйте еще раз."),
            ft.ElevatedButton("Попробовать ещё", on_click=lambda e: MainController.restart(self.current_page)),
        ]