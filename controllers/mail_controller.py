from __future__ import annotations

from typing import Callable, TYPE_CHECKING

import flet as ft

from state.app_context import AppContext
from utils.navigation import navigate

try:
    from ui.components.popup_antivirus import AntivirusPopup
    from ui.components.popup_boss import BossPopup
except ModuleNotFoundError:
    from ui.popup_antivirus import AntivirusPopup
    from ui.popup_boss import BossPopup

if TYPE_CHECKING:
    from models.mail import Mail


class MailController:
    @staticmethod
    def get_mail(ctx: AppContext, mail_id: int) -> "Mail | None":
        return ctx.game.mails.get(mail_id)

    @staticmethod
    def show_popup(
        page: ft.Page,
        event_type: str,
        text: str,
        on_close_callback: Callable[[], None],
    ) -> None:
        def close_popup(e) -> None:
            popup.open = False
            page.update()
            on_close_callback()

        popup_class = AntivirusPopup if event_type == "antivirus" else BossPopup
        popup = popup_class(text, close_popup)

        page.overlay.append(popup)
        popup.open = True
        page.update()

    @staticmethod
    def answer_handler(
        page: ft.Page,
        ctx: AppContext,
        mail_id: int,
        user_answer: bool,
    ) -> bool:
        """Обрабатывает ответ пользователя.

        Возвращает True, если навигация уже выполнена или отложена до закрытия popup.
        Возвращает False, если экран может сам локально обновиться без перехода.
        """

        mail = MailController.get_mail(ctx, mail_id)
        if mail is None or mail_id in ctx.game.answered_mails:
            return False

        ctx.game.answered_mails.add(mail_id)

        def navigate_after_action() -> None:
            if ctx.game.is_failed():
                navigate(page, "/bad_ending")
            elif ctx.game.is_finished():
                navigate(page, "/good_ending")
            else:
                navigate(page, "/")

        if mail.right_answer != user_answer:
            ctx.game.errors += 1
            MailController.show_popup(
                page,
                mail.bad_event.event_type,
                mail.bad_event.text,
                navigate_after_action,
            )
            return True

        if ctx.game.is_failed() or ctx.game.is_finished():
            navigate_after_action()
            return True

        return False
