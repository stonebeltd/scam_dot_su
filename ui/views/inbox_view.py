from __future__ import annotations

from typing import Optional

import flet as ft

from controllers.inbox_controller import InboxController
from controllers.mail_controller import MailController
from state.app_context import AppContext
from ui.theme import (
    BACKGROUND_COLOR,
    BODY_STYLE,
    ERROR_COLOR,
    PRIMARY_COLOR,
    SUBJECT_STYLE,
    SURFACE_COLOR,
    TITLE_STYLE,
)
from utils.navigation import navigate


class InboxView(ft.View):
    def __init__(self, page: ft.Page, ctx: AppContext):
        super().__init__(route="/")
        self.current_page = page
        self.ctx = ctx
        self.right_panel = ft.Container(
            expand=True,
            content=self._empty_right_panel(),
            bgcolor=BACKGROUND_COLOR,
            padding=ft.Padding.all(16),
        )


        self.bgcolor = BACKGROUND_COLOR
        self.spacing = 0
        self.padding = ft.Padding.all(0)
        self.error_text = ft.Text(
            self._errors_label(),
            color=ft.Colors.WHITE,
        )
        self.mail_list = self._make_mail_list_column()
        if self.is_mobile:
            self._build_mobile_layout()
        else:
            self._build_desktop_layout()
        if self.ctx.mail_id and self.current_page.route == '/':
            self._show_mail_in_panel()
        page.on_resize = self._on_size_change

    def _errors_label(self) -> str:
        return f"Ошибок: {self.ctx.game.errors} / {self.ctx.game.max_errors}"

    def _empty_right_panel(self):
        """Центрированный текст, когда письмо не выбрано."""
        return ft.Container(
            expand=True,
            content=ft.Text(
                "Выберите письмо",
                color=ft.Colors.GREY_400,
                size=18,
                overflow=ft.TextOverflow.ELLIPSIS,
                max_lines=1,
            ),
            alignment=ft.Alignment.CENTER,
        )

    @property
    def is_mobile(self):
        return self.current_page.width <= 600 if self.current_page.width else False

    def _on_size_change(self, e: ft.PageResizeEvent):
        if self.is_mobile:
            self._build_mobile_layout()
            if self.ctx.mail_id:
                self.open_mail(self.ctx.mail_id)
        else:
            self._build_desktop_layout()
        self.update()

    @property
    def _mail_list(self):
        mails = InboxController.get_unanswered_mails(self.ctx)
        return self._build_mail_list_items(mails)

    def _make_mail_list_column(self):
        return ft.Column(
            self._mail_list, scroll=ft.ScrollMode.AUTO, expand=True, spacing=0
        )

    def _build_mobile_layout(self):
        self.controls = [
            ft.Container(
                expand=True,
                content=ft.Column(
                    [
                        self._build_header(),
                        ft.Divider(height=1, color=ft.Colors.GREY_700),
                        self.mail_list,
                    ]
                ),
                bgcolor=SURFACE_COLOR,
            )
        ]

    def _build_desktop_layout(self):
        left_panel = ft.Container(
            expand=False,
            width=350,
            content=ft.Column(
                [
                    self._build_header(),
                    ft.Divider(height=1, color=ft.Colors.GREY_700),
                    self.mail_list,
                ]
            ),
            bgcolor=SURFACE_COLOR,
        )

        self.controls = [
            ft.Row(
                [
                    left_panel,
                    ft.VerticalDivider(width=1, color=ft.Colors.GREY_800),
                    self.right_panel,
                ],
                expand=True,
                spacing=0,
            )
        ]

    def _build_header(self):
        return ft.Container(
            content=ft.Row(
                [
                    ft.Row(
                        [
                            ft.Icon(ft.Icons.INBOX, color=PRIMARY_COLOR),
                            ft.Text(
                                "Входящие",
                                style=TITLE_STYLE,
                                overflow=ft.TextOverflow.ELLIPSIS,
                                max_lines=1,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.START,
                        spacing=5,
                    ),
                    ft.Container(expand=True),
                    ft.Container(
                        content=self.error_text,
                        bgcolor=ERROR_COLOR,
                        padding=ft.Padding.symmetric(horizontal=12, vertical=4),
                        border_radius=ft.BorderRadius.all(20),
                    ),
                ],
            ),
            padding=ft.Padding.only(left=12, right=12, top=12),
        )

    def _build_mail_list_items(self, mails):
        items = []
        for m in mails:
            subject_text = ft.Text(
                m.subject,
                weight=ft.FontWeight.BOLD,
                color=ft.Colors.WHITE,
                max_lines=1,
                overflow=ft.TextOverflow.ELLIPSIS,
            )
            items.append(
                ft.Card(
                    content=ft.Container(
                        content=ft.ListTile(
                            leading=ft.Icon(
                                ft.Icons.MAIL, color=PRIMARY_COLOR, size=20
                            ),
                            title=subject_text,
                            subtitle=ft.Text(
                                m.sender,
                                color=ft.Colors.GREY_400,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            on_click=lambda e, mid=m.id: self.open_mail(mid),
                            dense=True,
                            shape=ft.RoundedRectangleBorder(radius=10),
                        ),
                    ),
                    shape=ft.RoundedRectangleBorder(radius=10),
                    elevation=0,
                    bgcolor=ft.Colors.BLACK_26,
                )
            )
        return items

    def open_mail(self, mail_id: int):
        self.ctx.mail_id = mail_id
        if self.is_mobile:
            self.current_page.on_resize = None
            navigate(self.current_page, "/mail")
        else:
            self._show_mail_in_panel()

    def _show_mail_in_panel(self):
        mail = MailController.get_mail(self.ctx)
        if not mail:
            self.right_panel.content = ft.Text(
                "Письмо не найдено",
                color=ft.Colors.RED_400,
                overflow=ft.TextOverflow.ELLIPSIS,
                max_lines=1,
            )
            self.update()
            return

        content = ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(ft.Icons.EMAIL, color=PRIMARY_COLOR),
                        ft.Text(mail.subject, style=SUBJECT_STYLE, expand=True),
                    ],
                    spacing=10,
                ),
                ft.Text(mail.sender, size=14, color=ft.Colors.GREY_400),
                ft.Divider(height=1, color=ft.Colors.GREY_700),
                ft.Text(mail.body, style=BODY_STYLE, selectable=True),
                ft.Divider(height=1, color=ft.Colors.GREY_700),
                ft.Row(
                    [
                        ft.Button(
                            "Отклонить",
                            icon=ft.Icon(ft.Icons.CLOSE_ROUNDED, color=ft.Colors.WHITE),
                            on_click=lambda _: self._answer_mail(False),
                            style=ft.ButtonStyle(
                                bgcolor=ERROR_COLOR,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=6),
                            ),
                        ),
                        ft.Button(
                            "Принять",
                            icon=ft.Icon(ft.Icons.CHECK_ROUNDED, color=ft.Colors.WHITE),
                            on_click=lambda _: self._answer_mail(True),
                            style=ft.ButtonStyle(
                                bgcolor=PRIMARY_COLOR,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=6),
                            ),
                        ),
                    ],
                    spacing=15,
                ),
            ],
            spacing=15,
            expand=True,
        )

        self.right_panel.content = content
        try:
            self.update()
        except:
            ...

    def _update_error_text(self):
        self.error_text.value = self._errors_label()
        self.update()

    def _answer_mail(self, user_accepted: bool):
        self.right_panel.content = self._empty_right_panel()
        self.update()
        MailController.answer_handler(
            self.current_page, self.ctx, user_accepted
        )

        self._update_error_text()
        self._refresh_list()
        self.update()

    def _refresh_list(self):
        self.mail_list.controls.clear()
        self.mail_list.controls.extend(self._mail_list)
        self.update()
