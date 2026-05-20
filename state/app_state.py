from typing import Dict, List, Set, Optional
from models.mail import Mail
from services.mail_service import MailService
import flet as ft

class AppState:
    MAX_ERRORS = 3
    INIT_MAILS_QUANTITY = 0
    mails = {}
    errors = 0
    answered_mails = set()
    page = None
