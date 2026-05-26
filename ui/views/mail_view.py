import flet as ft

from controllers.mail_controller import MailController
from ui.theme import (
    BACKGROUND_COLOR,
    BODY_STYLE,
    ERROR_COLOR,
    PRIMARY_COLOR,
    SUBJECT_STYLE,
)


class MailView(ft.View):
    def __init__(self, page: ft.Page, mail_id: int):
        super().__init__(route=f"/mail_{mail_id}")
        self.current_page = page
        self.mail_id = mail_id
        self.mail = MailController.get_mail(self.current_page, mail_id)

        self.bgcolor = BACKGROUND_COLOR
        self.padding = ft.Padding.all(0)
        self.spacing = 0

        if not self.mail:
            self.controls = [self._not_found_content()]
            return

        self.controls = [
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
                            # variant=ft.ButtonVariant.ELEVATED,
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
                            # variant=ft.ButtonVariant.ELEVATED,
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
                spacing=15,
            ),
        )

    def _navigate(self, route: str):
        if hasattr(self.current_page, "navigate"):
            self.current_page.navigate(route)
        else:
            self.current_page.go(route)

    def _go_back(self):
        self._navigate("/")

    def _submit_answer(self, user_accepted: bool):
        route_before = self.current_page.route
        MailController.answer_handler(self.current_page, self.mail_id, user_accepted)

        # If the controller did not move to an ending screen, return to inbox so
        # the answered mail disappears from the list after route rebuild.
        if self.current_page.route == route_before:
            self._navigate("/")
