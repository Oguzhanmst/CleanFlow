import flet as ft
from ui.theme import DARK_THEME


def show_table_button(page: ft.Page, on_click=None) -> ft.Container:
    return ft.Container(
        margin=ft.Margin(10, 0, 10, 10),
        padding=ft.Padding.all(14),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(8),
        on_click=on_click,
        content=ft.Row(
            spacing=8,
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.TABLE_VIEW_OUTLINED,
                    size=18,
                    color=DARK_THEME["text"],
                ),
                ft.Text(
                    "Tabloyu Görüntüle",
                    size=13,
                    color=DARK_THEME["text"],
                ),
            ],
        ),
    )