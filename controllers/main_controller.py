import flet as ft


class MainController:
    @staticmethod
    def restart(page: ft.Page):
        page.errors = 0
        page.answered_mails = set()
        
        page.go("/")