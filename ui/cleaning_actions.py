import flet as ft
from ui.theme import DARK_THEME


#her butonu tek tek tanımlamamak için burada bir fonskiyon yazıyoruz bize buton döndürmesi için
# istediğimiz parametreer icon ve text
#container oluşu icon ve texti aynı anda kullanabilmek adına.

def action_button(text: str, icon, on_click=None) -> ft.Container:
    return ft.Container(
        expand=True,
        padding=ft.Padding(10, 8, 10, 8),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(8),
        on_click=on_click,
        content=ft.Row(
            spacing=6,
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Icon(icon, size=16, color=DARK_THEME["text"]),
                ft.Text(text, size=12, color=DARK_THEME["text"]),
            ],
        ),
    )


def cleaning_actions(
    page: ft.Page,
    on_remove_duplicates=None,
    on_clean_column_names=None,
    on_clean_spaces=None,
    on_standardize_missing=None,
    on_remove_empty_rows=None,
    on_remove_empty_columns=None,
) -> ft.Container:
    return ft.Container(
        margin=ft.Margin(10, 0, 10, 10),
        padding=ft.Padding.all(10),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(8),
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text(
                    "Temizleme İşlemleri",
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=DARK_THEME["text"],
                ),
                ft.Column(
                    spacing=8,
                    controls=[
                        ft.Row(
                            spacing=8,
                            controls=[
                                action_button(
                                    "Duplicate Temizle",
                                    ft.Icons.CONTENT_COPY_OUTLINED,
                                    on_remove_duplicates,
                                ),
                                action_button(
                                    "Kolon Adlarını Temizle",
                                    ft.Icons.CLEANING_SERVICES_OUTLINED,
                                    on_clean_column_names,

                                ),
                            ],
                        ),
                        ft.Row(
                            spacing=8,
                            controls=[
                                action_button(
                                    "Boşlukları Temizle",
                                    ft.Icons.TABLE_ROWS_OUTLINED,
                                    on_clean_spaces,

                                ),
                                action_button(
                                    "Boş Değerleri Düzenle",
                                    ft.Icons.VIEW_COLUMN_OUTLINED,
                                    on_standardize_missing,

                                ),
                            ],
                        ),
                        ft.Row(
                            spacing=8,
                            controls=[
                                action_button(
                                    "Boş Satırları Sil",
                                    ft.Icons.TABLE_ROWS_OUTLINED,
                                    on_remove_empty_rows,
                                ),
                                action_button(
                                    "Boş Kolonları Sil",
                                    ft.Icons.VIEW_COLUMN_OUTLINED,
                                    on_remove_empty_columns,
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        ),
    )