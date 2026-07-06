import flet as ft

from ui.theme import DARK_THEME


def header(page: ft.Page) -> ft.Container:

    # "ayarlar" butonu özellikleri ve eklenmesi.
    settings_button = ft.Container(
        content=ft.Row(
            spacing=5,
            controls=[
                ft.Icon(ft.Icons.SETTINGS_OUTLINED, size=16, color=DARK_THEME["text"]),
                ft.Text("Ayarlar", size=12, color=DARK_THEME["text"]),
            ]
        )
    )

    # "son eklenen dosya" butonu özellikleri ve eklenmesi.
    add_ended_file = ft.Container(
        content=ft.Row(
            spacing=5,
            controls=[
                ft.Icon(ft.Icons.FILE_OPEN, size=16, color=DARK_THEME["text"]),
                ft.Text("Son Eklenen Dosya", size=12, color=DARK_THEME["text"]),
            ]
        )
    )

    # "tema değişimi" butonu özellikleri ve eklenmesi.
    theme_button = ft.Container(
        padding=ft.Padding(left=10, right=10, top=3, bottom=3),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(5),
        content=ft.Row(
            controls=[
                ft.Icon(ft.Icons.LIGHT_MODE_OUTLINED, size=16, color=DARK_THEME["text"]),
                ft.Text("Açık Tema", size=12, color=DARK_THEME["text"]),
            ]
        )
    )

    #geri dönüş için container veriyoruz tüm elementleri burada topluyoruz.
    return ft.Container(
        padding=ft.Padding(left=10, right=10, top=10, bottom=10),
        margin=ft.Margin(0,0,0,10),
        border = ft.Border(bottom=ft.BorderSide(1,DARK_THEME["border"])),
        content=ft.Row(
            controls=[
                ft.Row(
                    controls=[
                        settings_button,
                        add_ended_file
                    ],
                    spacing=10,
                ),
                theme_button
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN

        )
    )