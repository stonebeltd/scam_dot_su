import flet as ft

# Цветовая схема (тёмная)
PRIMARY_COLOR = ft.Colors.BLUE_400
PRIMARY_LIGHT_COLOR = ft.Colors.BLUE_200
ERROR_COLOR = ft.Colors.RED_400
BACKGROUND_COLOR = ft.Colors.GREY_900
SURFACE_COLOR = ft.Colors.GREY_800
SHADOW_COLOR = ft.Colors.BLACK_38

# Текстовые стили
TITLE_STYLE = ft.TextStyle(size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
SUBJECT_STYLE = ft.TextStyle(size=18, weight=ft.FontWeight.W_500, color=ft.Colors.WHITE)
BODY_STYLE = ft.TextStyle(size=16, color=ft.Colors.GREY_300)


# Базовый стиль для кнопок (используем Button с variant Elevated)
def elevated_button_style(bgcolor=None, color=ft.Colors.WHITE):
    return ft.ButtonStyle(
        shape=ft.RoundedRectangleBorder(radius=8),
        padding=ft.Padding.all(10),
        bgcolor=bgcolor,
        color=color,
    )
