from __future__ import annotations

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
        self.selected_mail_id: int | None = None
        self.right_panel = ft.Container(expand=True, content=self._empty_right_panel())

        self.is_mobile = page.width < 600 if page.width else False

        self.bgcolor = BACKGROUND_COLOR
        self.spacing = 0
        self.padding = ft.Padding.all(0)
        self.error_text = ft.Text(
            self._errors_label(),
            color=ft.Colors.WHITE,
        )
        if self.is_mobile:
            self._build_mobile_layout()
        else:
            self._build_desktop_layout()

    def _errors_label(self) -> str:
        return f"Ошибок: {self.ctx.game.errors} / {self.ctx.game.max_errors}"

    def _empty_right_panel(self):
        """Центрированный текст, когда письмо не выбрано."""
        return ft.Container(
            expand=True,
            content=ft.Text("Выберите письмо", color=ft.Colors.GREY_400, size=18),
            alignment=ft.Alignment.CENTER,
        )

    def _build_mobile_layout(self):
        mails = InboxController.get_unanswered_mails(self.ctx)
        items = self._build_mail_list_items(mails, mobile=True)
        self.controls = [
            ft.Container(
                expand=True,
                content=ft.Column(
                    [
                        self._build_header(),
                        ft.Divider(height=1, color=ft.Colors.GREY_700),
                        ft.Column(
                            items, scroll=ft.ScrollMode.AUTO, expand=True, spacing=0
                        ),
                    ]
                ),
                bgcolor=SURFACE_COLOR,
            )
        ]

    def _build_desktop_layout(self):
        mails = InboxController.get_unanswered_mails(self.ctx)
        items = self._build_mail_list_items(mails, mobile=False)

        left_panel = ft.Container(
            expand=False,
            width=350,
            content=ft.Column(
                [
                    self._build_header(),
                    ft.Divider(height=1, color=ft.Colors.GREY_700),
                    ft.Column(items, scroll=ft.ScrollMode.AUTO, expand=True, spacing=0),
                ]
            ),
            bgcolor=SURFACE_COLOR,
        )

        right_panel = ft.Container(
            expand=True,
            content=self.right_panel,
            bgcolor=BACKGROUND_COLOR,
            padding=ft.Padding.all(16),
        )

        self.controls = [
            ft.Row(
                [
                    left_panel,
                    ft.VerticalDivider(width=1, color=ft.Colors.GREY_800),
                    right_panel,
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
                            ft.Text("Входящие", style=TITLE_STYLE),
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

    def _build_mail_list_items(self, mails, mobile=False):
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
                            on_click=lambda e, mid=m.id: self.open_mail(mid, mobile),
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

    def open_mail(self, mail_id: int, mobile=False):
        if mobile:
            navigate(self.current_page, f"/mail_{mail_id}")
        else:
            self.selected_mail_id = mail_id
            self._show_mail_in_panel(mail_id)

    def _show_mail_in_panel(self, mail_id: int):
        mail = MailController.get_mail(self.ctx, mail_id)
        if not mail:
            self.right_panel.content = ft.Text(
                "Письмо не найдено", color=ft.Colors.RED_400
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
                            on_click=lambda _: self._answer_mail(mail_id, False),
                            style=ft.ButtonStyle(
                                bgcolor=ERROR_COLOR,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=6),
                            ),
                        ),
                        ft.Button(
                            "Принять",
                            icon=ft.Icon(ft.Icons.CHECK_ROUNDED, color=ft.Colors.WHITE),
                            on_click=lambda _: self._answer_mail(mail_id, True),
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
        self.update()

    def _update_error_text(self):
        self.error_text.value = self._errors_label()
        self.update()

    def _answer_mail(self, mail_id: int, user_accepted: bool):
        navigation_deferred_or_done = MailController.answer_handler(
            self.current_page, self.ctx, mail_id, user_accepted
        )

        if navigation_deferred_or_done:
            return

        self._update_error_text()
        self._refresh_list()
        self.right_panel.content = self._empty_right_panel()
        self.update()

    def _refresh_list(self):
        mails = InboxController.get_unanswered_mails(self.ctx)
        new_items = self._build_mail_list_items(mails, mobile=False)
        left_col = self.controls[0].controls[0].content
        left_col.controls[2] = ft.Column(
            new_items, scroll=ft.ScrollMode.AUTO, expand=True, spacing=0
        )
        self._update_error_text()
        self.update()
