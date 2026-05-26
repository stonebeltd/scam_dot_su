from __future__ import annotations

import flet as ft

from controllers.main_controller import MainController
from state.app_context import AppContext
from ui.theme import BACKGROUND_COLOR


class BadEndingView(ft.View):
    def __init__(self, page: ft.Page, ctx: AppContext):
        super().__init__(route="/bad_ending")
        self.current_page = page
        self.ctx = ctx

        dark_red = ft.Colors.RED_900

        self.controls = [
            ft.Container(
                content=ft.Column(
                    [
                        # Верхняя полоса
                        ft.Container(
                            content=ft.Text(
                                "МИНИСТЕРСТВО ИНФОРМАЦИИ",
                                size=14,
                                weight=ft.FontWeight.W_600,
                                color=ft.Colors.GREY_400,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            width=float("inf"),
                            padding=ft.Padding(top=15, bottom=8, left=0, right=0),
                            bgcolor=ft.Colors.BLACK54,
                        ),
                        ft.Container(height=40),
                        # Основной блок
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Icon(
                                        ft.Icons.DANGEROUS_OUTLINED,
                                        size=64,
                                        color=dark_red,
                                    ),
                                    ft.Container(height=30),
                                    ft.Text(
                                        "ПРИКАЗ\n\nОБ УВОЛЬНЕНИИ",
                                        size=28,
                                        weight=ft.FontWeight.W_600,
                                        color=ft.Colors.WHITE,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    ft.Container(height=20),
                                    ft.Container(
                                        width=100,
                                        height=1,
                                        bgcolor=dark_red,
                                    ),
                                    ft.Container(height=25),
                                    ft.Text(
                                        "За неудовлетворительное\nвыполнение служебного задания",
                                        size=18,
                                        weight=ft.FontWeight.W_400,
                                        color=ft.Colors.GREY_300,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    ft.Container(height=15),
                                    ft.Text(
                                        f"Ошибок допущено: {self.ctx.game.errors}",
                                        size=18,
                                        weight=ft.FontWeight.W_500,
                                        color=ft.Colors.WHITE,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    ft.Container(height=30),
                                    ft.Column(
                                        [
                                            ft.Text(
                                                "Начальник отдела кадров",
                                                size=12,
                                                color=ft.Colors.GREY_500,
                                                text_align=ft.TextAlign.CENTER,
                                            ),
                                            ft.Container(height=5),
                                            ft.Text(
                                                "__________________",
                                                size=12,
                                                color=ft.Colors.GREY_500,
                                                text_align=ft.TextAlign.CENTER,
                                            ),
                                            ft.Text(
                                                "Н.В. Солодкая",
                                                size=11,
                                                color=ft.Colors.GREY_500,
                                                text_align=ft.TextAlign.CENTER,
                                            ),
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        spacing=0,
                                    ),
                                    ft.Container(height=40),
                                    ft.ElevatedButton(
                                        "ПРОДОЛЖИТЬ",
                                        on_click=lambda e: MainController.restart(
                                            self.current_page, self.ctx
                                        ),
                                        style=ft.ButtonStyle(
                                            bgcolor=dark_red,
                                            color=ft.Colors.WHITE,
                                            shape=ft.RoundedRectangleBorder(radius=2),
                                            padding=ft.Padding(
                                                top=12, bottom=12, left=35, right=35
                                            ),
                                            text_style=ft.TextStyle(
                                                size=14,
                                                weight=ft.FontWeight.W_500,
                                            ),
                                        ),
                                    ),
                                    ft.Container(height=15),
                                    # Штамп "УВОЛЕН"
                                    ft.Container(
                                        content=ft.Text(
                                            "УВОЛЕНО",
                                            size=32,
                                            weight=ft.FontWeight.BOLD,
                                            color=dark_red,
                                            italic=True,
                                        ),
                                        rotate=ft.Rotate(angle=-0.15),  # лёгкий наклон
                                        opacity=0.85,
                                    ),
                                    ft.Container(height=15),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=0,
                            ),
                            expand=True,
                        ),
                        ft.Container(height=30),
                        ft.Container(
                            content=ft.Text(
                                "СЛУЖЕБНЫЙ ДОКУМЕНТ",
                                size=10,
                                weight=ft.FontWeight.W_400,
                                color=ft.Colors.GREY_600,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            width=float("inf"),
                            padding=ft.Padding(top=8, bottom=12, left=0, right=0),
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=0,
                ),
                expand=True,
                bgcolor=BACKGROUND_COLOR,
            )
        ]
        self.bgcolor = BACKGROUND_COLOR
        self.padding = 0