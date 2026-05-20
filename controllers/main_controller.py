from state.app_state import AppState


class MainController:
    @staticmethod
    def restart():
        AppState.errors = 0
        AppState.answered_mails = set()
        AppState.page.go("/")
