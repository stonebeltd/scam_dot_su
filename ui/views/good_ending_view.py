import flet as ft

from controllers.main_controller import MainController
from state.app_context import AppContext
from ui.theme import BACKGROUND_COLOR, PRIMARY_COLOR


class GoodEndingView(ft.View):
    def __init__(self, page: ft.Page, ctx: AppContext):
        super().__init__(route="/good_ending")
        self.current_page = page
        self.ctx = ctx
        
        # Строгие цвета
        dark_red = ft.Colors.RED_900
        dark_grey = ft.Colors.GREY_800
        
        self.controls = [
            ft.Container(
                content=ft.Column(
                    [
                        # Верхняя строгая полоса
                        ft.Container(
                            content=ft.Text(
                                "МИНИСТЕРСТВО ИНФОРМАЦИИ",
                                size=14,
                                weight=ft.FontWeight.W_600,
                                color=ft.Colors.GREY_400,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            width=float("inf"),
                            padding=ft.Padding(top=15, bottom=8, left=0, right=0),
                            bgcolor=ft.Colors.BLACK54,
                        ),
                        
                        ft.Container(height=40),
                        
                        # Основной контент
                        ft.Container(
                            content=ft.Column(
                                [
                                    # Герб (звезда)
                                    ft.Icon(
                                        ft.Icons.STAR_OUTLINE,
                                        size=64,
                                        color=dark_red,
                                    ),
                                    
                                    ft.Container(height=30),
                                    
                                    # Строгий заголовок (убрал letter_spacing)
                                    ft.Text(
                                        "ПРИКАЗ\n\nВыразить благодарность\nв устной форме",
                                        size=28,
                                        weight=ft.FontWeight.W_600,
                                        color=ft.Colors.WHITE,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    
                                    ft.Container(height=20),
                                    
                                    # Линия-разделитель
                                    ft.Container(
                                        width=100,
                                        height=1,
                                        bgcolor=dark_red,
                                    ),
                                    
                                    ft.Container(height=25),
                                    
                                    # Основной текст
                                    ft.Text(
                                        "\nЗа успешное выполнение\nслужебного задания",
                                        size=18,
                                        weight=ft.FontWeight.W_400,
                                        color=ft.Colors.GREY_300,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    
                                    ft.Container(height=15),
                                    
                                    ft.Text(
                                        f"Ошибок допущено: {self.ctx.game.errors}",
                                        size=18,
                                        weight=ft.FontWeight.W_500,
                                        color=ft.Colors.WHITE,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    
                                    ft.Container(height=30),
                                    
                                    # Подпись
                                    ft.Column(
                                        [
                                            ft.Text(
                                                "Начальник отдела кадров",
                                                size=12,
                                                color=ft.Colors.GREY_500,
                                                text_align=ft.TextAlign.CENTER,
                                            ),
                                            ft.Container(height=5),
                                            ft.Text(
                                                "__________________",
                                                size=12,
                                                color=ft.Colors.GREY_500,
                                                text_align=ft.TextAlign.CENTER,
                                            ),
                                            ft.Text(
                                                "Н.В. Солодкая",
                                                size=12,
                                                color=ft.Colors.GREY_500,
                                                text_align=ft.TextAlign.CENTER,
                                            ),
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        spacing=0,
                                    ),
                                    
                                    ft.Container(height=40),
                                    
                                    # Кнопка (убрал letter_spacing)
                                    ft.ElevatedButton(
                                        "ПРОДОЛЖИТЬ",
                                        on_click=lambda e: MainController.restart(
                                            self.current_page, self.ctx
                                        ),
                                        style=ft.ButtonStyle(
                                            bgcolor=dark_red,
                                            color=ft.Colors.WHITE,
                                            shape=ft.RoundedRectangleBorder(radius=2),
                                            padding=ft.Padding(top=12, bottom=12, left=35, right=35),
                                            text_style=ft.TextStyle(
                                                size=14,
                                                weight=ft.FontWeight.W_500,
                                            ),
                                        ),
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=0,
                            ),
                            expand=True,
                        ),
                        
                        ft.Container(height=30),
                        
                        # Нижняя строгая полоса
                        ft.Container(
                            content=ft.Text(
                                "СЛУЖЕБНЫЙ ДОКУМЕНТ",
                                size=10,
                                weight=ft.FontWeight.W_400,
                                color=ft.Colors.GREY_600,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            width=float("inf"),
                            padding=ft.Padding(top=8, bottom=12, left=0, right=0),
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=0,
                ),
                expand=True,
                bgcolor=BACKGROUND_COLOR,
            )
        ]
        self.bgcolor = BACKGROUND_COLOR
        self.padding = 0
