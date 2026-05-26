from __future__ import annotations

import flet as ft

from controllers.main_controller import MainController
from state.app_context import AppContext
from ui.theme import BACKGROUND_COLOR, ERROR_COLOR


class BadEndingView(ft.View):
    def __init__(self, page: ft.Page, ctx: AppContext):
        super().__init__(route="/bad_ending")
        self.current_page = page
        self.ctx = ctx
        self.controls = [
            ft.Container(
                content=ft.Column(
                    [
                        ft.Icon(
                            ft.Icons.SENTIMENT_DISSATISFIED, size=80, color=ERROR_COLOR
                        ),
                        ft.Text(
                            "ВЫ ПРОИГРАЛИ",
                            size=32,
                            weight=ft.FontWeight.BOLD,
                            color=ERROR_COLOR,
                        ),
                        ft.Container(height=20),
                        ft.Text(
                            f"Вы допустили {self.ctx.game.errors} ошибок.",
                            size=18,
                            text_align=ft.TextAlign.CENTER,
                            color=ft.Colors.GREY_300,
                        ),
                        ft.Text(
                            "Вы пока не готовы к реальному собеседованию в министерство информации",
                            size=18,
                            text_align=ft.TextAlign.CENTER,
                            color=ft.Colors.GREY_300,
                        ),
                        ft.Text(
                            "Но это всего лишь тренажёр - попробуйте еще раз.",
                            size=18,
                            text_align=ft.TextAlign.CENTER,
                            color=ft.Colors.GREY_300,
                        ),
                        ft.Container(height=30),
                        ft.ElevatedButton(
                            "Попробовать ещё",
                            on_click=lambda e: MainController.restart(
                                self.current_page, self.ctx
                            ),
                            style=ft.ButtonStyle(
                                shape=ft.RoundedRectangleBorder(radius=8),
                                padding=ft.Padding.all(15),
                                bgcolor=ERROR_COLOR,
                                color=ft.Colors.WHITE,
                            ),
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                expand=True,
                alignment=ft.Alignment.CENTER,
            )
        ]
        self.bgcolor = BACKGROUND_COLOR
