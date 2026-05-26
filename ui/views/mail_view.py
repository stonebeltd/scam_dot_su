from __future__ import annotations

import flet as ft

from controllers.mail_controller import MailController
from state.app_context import AppContext
from ui.theme import (
    BACKGROUND_COLOR,
    BODY_STYLE,
    ERROR_COLOR,
    PRIMARY_COLOR,
    SUBJECT_STYLE,
)
from utils.navigation import navigate


class MailView(ft.View):
    def __init__(self, page: ft.Page, ctx: AppContext):
        super().__init__(route="/mail")
        self.current_page = page
        self.ctx = ctx
        self.mail = MailController.get_mail(self.ctx)

        if self.mail is None:
            self.controls = [self._not_found_content()]
        else:
            self.controls = self._mail_content()

        self.bgcolor = BACKGROUND_COLOR
        self.padding = ft.Padding.all(0)
        self.spacing = 0
        self.current_page.on_resize = self._on_resize

    def _on_resize(self, e: ft.PageResizeEvent):
        if e.width >= 600:
            self._go_back()

    def _mail_content(self):
        if not self.mail:
            return []
        return [
            ft.Container(
                content=ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Icon(ft.Icons.EMAIL, color=PRIMARY_COLOR),
                                ft.Text(
                                    self.mail.subject, style=SUBJECT_STYLE, expand=True
                                ),
                            ],
                            spacing=10,
                        ),
                        ft.Text(self.mail.sender, size=14, color=ft.Colors.GREY_400),
                    ]
                ),
                padding=ft.Padding.all(16),
            ),
            ft.Divider(height=1, color=ft.Colors.GREY_800),
            ft.Container(
                content=ft.Text(self.mail.body, style=BODY_STYLE, selectable=True),
                padding=ft.Padding.all(16),
                expand=True,
            ),
            ft.Divider(height=1, color=ft.Colors.GREY_800),
            ft.Container(
                content=ft.Row(
                    [
                        ft.Button(
                            "Отклонить",
                            icon=ft.Icon(ft.Icons.CLOSE_ROUNDED, color=ft.Colors.WHITE),
                            on_click=lambda _: self._submit_answer(False),
                            style=ft.ButtonStyle(
                                bgcolor=ERROR_COLOR,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=6),
                            ),
                        ),
                        ft.Button(
                            "Принять",
                            icon=ft.Icon(ft.Icons.CHECK_ROUNDED, color=ft.Colors.WHITE),
                            on_click=lambda _: self._submit_answer(True),
                            style=ft.ButtonStyle(
                                bgcolor=PRIMARY_COLOR,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=6),
                            ),
                        ),
                        ft.Container(expand=True),
                        ft.TextButton(
                            "Назад",
                            icon=ft.Icon(ft.Icons.ARROW_BACK, color=ft.Colors.GREY_400),
                            on_click=lambda _: self._go_back(),
                            style=ft.ButtonStyle(color=ft.Colors.GREY_400),
                        ),
                    ],
                    spacing=15,
                ),
                padding=ft.Padding.all(16),
            ),
        ]

    def _not_found_content(self):
        return ft.Container(
            expand=True,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                [
                    ft.Text("Письмо не найдено", color=ft.Colors.RED_400, size=18),
                    ft.TextButton(
                        "Назад",
                        icon=ft.Icon(ft.Icons.ARROW_BACK, color=ft.Colors.GREY_400),
                        on_click=lambda _: self._go_back(),
                        style=ft.ButtonStyle(color=ft.Colors.GREY_400),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )

    def _go_back(self):
        navigate(self.current_page, "/")

    def _submit_answer(self, user_accepted: bool):
        navigation_deferred_or_done = MailController.answer_handler(
            self.current_page, self.ctx, user_accepted
        )
        if not navigation_deferred_or_done:
            navigate(self.current_page, "/")
