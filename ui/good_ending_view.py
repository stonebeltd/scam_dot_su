from __future__ import annotations

import flet as ft

from controllers.main_controller import MainController
from state.app_context import AppContext
from ui.theme import BACKGROUND_COLOR, PRIMARY_COLOR


class GoodEndingView(ft.View):
    def __init__(self, page: ft.Page, ctx: AppContext):
        super().__init__(route="/good_ending")
        self.current_page = page
        self.ctx = ctx
        self.controls = [
            ft.Container(
                content=ft.Column(
                    [
                        ft.Icon(
                            ft.Icons.SENTIMENT_SATISFIED, size=80, color=PRIMARY_COLOR
                        ),
                        ft.Text(
                            "Поздравляем!",
                            size=32,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.WHITE,
                        ),
                        ft.Container(height=20),
                        ft.Text(
                            f"Вы разобрали все письма с {self.ctx.game.errors} ошибками.",
                            size=18,
                            text_align=ft.TextAlign.CENTER,
                            color=ft.Colors.GREY_300,
                        ),
                        ft.Text(
                            "Министерство информации ждет вас!",
                            size=18,
                            text_align=ft.TextAlign.CENTER,
                            color=ft.Colors.GREY_300,
                        ),
                        ft.Container(height=30),
                        ft.Button(
                            "Играть снова",
                            on_click=lambda e: MainController.restart(
                                self.current_page, self.ctx
                            ),
                            style=ft.ButtonStyle(
                                bgcolor=PRIMARY_COLOR,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=8),
                                padding=ft.Padding.all(15),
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
