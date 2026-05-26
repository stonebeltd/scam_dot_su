from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Optional

from services.mail_service import MailService

if TYPE_CHECKING:
    from models.mail import Mail


@dataclass
class GameState:
    """Состояние одной игровой сессии."""

    mails: dict[int, "Mail"] = field(default_factory=dict)
    errors: int = 0
    answered_mails: set[int] = field(default_factory=set)
    max_errors: int = 3

    def reset(self, mail_service: MailService) -> None:
        self.mails = mail_service.load_mails()
        self.errors = 0
        self.answered_mails.clear()

    def is_failed(self) -> bool:
        return self.errors >= self.max_errors

    def is_finished(self) -> bool:
        return len(self.answered_mails) >= len(self.mails)


@dataclass
class AppContext:
    """Типизированный контекст приложения.

    Flet Page остается только UI-объектом, а игровые данные и сервисы живут здесь.
    """

    mail_service: MailService = field(default_factory=MailService)
    game: GameState = field(default_factory=GameState)
    mail_id: Optional[int] = None

    def __post_init__(self) -> None:
        self.game.reset(self.mail_service)
