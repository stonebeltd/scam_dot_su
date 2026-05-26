import asyncio
import random
import flet as ft


async def show_loading_screen(page: ft.Page):
    progress_bar = ft.ProgressBar(
        width=300,
        height=10,
        color=ft.Colors.RED_400,
        bgcolor=ft.Colors.GREY_800,
        value=0,
    )
    
    percent_text = ft.Text("0%", size=16, color=ft.Colors.GREY_400)
    status_text = ft.Text("Инициализация...", size=14, color=ft.Colors.GREY_400)
    
    loading_container = ft.Container(
        content=ft.Column(
            [
                ft.Text("scam.su", size=48, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ft.Container(height=30),
                ft.Row(
                    [progress_bar, ft.Container(width=10), percent_text],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Container(height=10),
                status_text,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        expand=True,
    )
    
    page.controls.clear()
    page.add(loading_container)
    page.update()
    
    loading_statuses = [
        "Безработицы нет, но никто не работает",
        "Никто не работает но план выполняется",
        "План выполняется, но всюду очереди",
        "Всюду очереди, но мы на пороге изобилия",
        "Мы на пороге изобилия, но все недовольны",
        "Все недовольны, но голосуют",
        "ЗА",
    ]
    
    freeze_points = sorted(random.sample(range(20, 81), 3))
    
    for i in range(101):
        progress_bar.value = i / 100
        percent_text.value = f"{i}%"
        
        if i % 10 == 0 and i > 0:
            status_text.value = random.choice(loading_statuses)
        
        page.update()
        
        await asyncio.sleep(0.03)
        
        if i in freeze_points:
            freeze_duration = random.uniform(1.5, 3.0)
            await asyncio.sleep(freeze_duration)
    
    page.update()
    await asyncio.sleep(0.5)