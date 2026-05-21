import flet as ft
from ui.views.inbox_view import InboxView
from ui.views.mail_view import MailView
from ui.views.good_ending_view import GoodEndingView
from ui.views.bad_ending_view import BadEndingView


class AppRouter:
    def __init__(self, page: ft.Page):
        self.page = page

    def route_change(self, e):
        if __debug__:
            print("!!! route_change", self.page.route)

        route = self.page.route
        self.page.views.clear()

        if route == "/":
            self.page.views.append(InboxView(self.page))

        elif route.startswith("/mail_"):
            mail_id = int(route.replace("/mail_", ""))
            self.page.views.append(MailView(self.page, mail_id))

        elif route == "/good_ending":
            self.page.views.append(GoodEndingView(self.page))

        elif route == "/bad_ending":
            self.page.views.append(BadEndingView(self.page))

        self.page.update()