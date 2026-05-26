from __future__ import annotations

from typing import TYPE_CHECKING

from state.app_context import AppContext

if TYPE_CHECKING:
    from models.mail import Mail


class InboxController:
    @staticmethod
    def get_unanswered_mails(ctx: AppContext) -> list["Mail"]:
        unanswered = [
            mail
            for mail in ctx.game.mails.values()
            if mail.id not in ctx.game.answered_mails
        ]
        return sorted(unanswered, key=lambda mail: mail.subject.lower())
