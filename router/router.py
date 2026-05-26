from __future__ import annotations

import re

import flet as ft

from state.app_context import AppContext
from ui.bad_ending_view import BadEndingView
from ui.good_ending_view import GoodEndingView
from ui.inbox_view import InboxView
from ui.mail_view import MailView


class AppRouter:
    def __init__(self, page: ft.Page, ctx: AppContext):
        self.page = page
        self.ctx = ctx

    def route_change(self, e) -> None:
        route = self.page.route or "/"

        views: list[ft.View] = [InboxView(self.page, self.ctx)]

        mail_id = self._extract_mail_id(route)
        if mail_id is not None:
            views.append(MailView(self.page, self.ctx, mail_id))
        elif route == "/good_ending":
            views.append(GoodEndingView(self.page, self.ctx))
        elif route == "/bad_ending":
            views.append(BadEndingView(self.page, self.ctx))
        elif route != "/":
            self.page.route = "/"

        self.page.views.clear()
        self.page.views.extend(views)
        self.page.update()

    def view_pop(self, e: ft.ViewPopEvent) -> None:
        if len(self.page.views) > 1:
            self.page.views.pop()

        top_view = self.page.views[-1]
        self.page.route = top_view.route
        self.page.update()

    @staticmethod
    def _extract_mail_id(route: str) -> int | None:
        # Поддерживаем старый маршрут /mail_1 и более обычный /mail/1.
        match = re.fullmatch(r"/mail_(\d+)", route) or re.fullmatch(r"/mail/(\d+)", route)
        if not match:
            return None
        return int(match.group(1))
