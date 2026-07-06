import flet as ft
from ui.theme import DARK_THEME


def export_buttons(page: ft.Page, on_export_csv=None,on_export_excel=None) -> ft.Container:

    # Temizleme butonları ile aynı mantıkta bir buton fonksiyonu tanımlıyoruz.
    def export_button(text: str, icon,on_click=None):
        return ft.Container(
            expand=True,
            padding=ft.Padding(12, 9, 12, 9),
            bgcolor=DARK_THEME["card"],
            border=ft.Border.all(1, DARK_THEME["border"]),
            border_radius=ft.BorderRadius.all(8),
            on_click=on_click,
            content=ft.Row(
                spacing=6,
                controls=[
                    ft.Icon(icon, size=16, color=DARK_THEME["special_button"]),
                    ft.Text(text, size=12, color=DARK_THEME["special_button"]),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
        )

    return ft.Container(
        margin=ft.Margin(10, 0, 10, 10),
        content=ft.Row(
            spacing=8,
            controls=[
                export_button("CSV Olarak Kaydet", ft.Icons.SAVE_ALT_OUTLINED,on_export_csv),
                export_button("Excel Olarak Kaydet", ft.Icons.TABLE_CHART_OUTLINED,on_export_excel),
            ],
        ),
    )