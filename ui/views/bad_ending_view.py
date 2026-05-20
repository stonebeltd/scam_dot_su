import flet as ft
from controllers.main_controller import MainController
from state.app_state import AppState


class BadEndingView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__(route="/bad_ending")

        self.controls = [
            ft.Text("ВЫ ПРОИГРАЛИ", size=28, weight=ft.FontWeight.BOLD),
            ft.Text(
                f"Вы допустили {AppState.errors} ошибок. "
                "Вы пока не готовы к реальному собеседованию в министрество информации",
                size=18,
            ),
            ft.Text("Но это всего лишь тренажёр - попробуйте еще раз."),
            ft.ElevatedButton("Попробовать ещё", on_click=MainController.restart),
        ]
