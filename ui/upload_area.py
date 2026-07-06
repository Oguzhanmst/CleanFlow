import flet as ft
from ui.theme import DARK_THEME

#parametre olarak bir dosya seçildiğinde ne olacağını belirten fonksiyon istiyoruz bu fonksiyon maindeki file pickerden gelecek.
def upload_area(page: ft.Page, on_pick_file) -> ft.Container:

    #dosya yükleme iconu
    upload_icon = ft.Icon(
        ft.Icons.UPLOAD_FILE_OUTLINED,
        size=24,
        color=DARK_THEME["text"],
    )

    # dosya yükleme yerine belirten text yazı
    upload_text = ft.Text(
        "CSV veya Excel dosyanızı seçebilirsiniz.",
        size=12,
        color=DARK_THEME["text"],
    )

    # dosya seçme ekranını açmak için kullandığımız buton bu dosya seçme fonksiyonunu çalıştıracaktır.
    browse_button = ft.Container(
        padding=ft.Padding(10, 5, 10, 5),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(8),
        on_click=on_pick_file, #on_clik tıklanma eylemini belirtmek için kullanılır.
        content=ft.Text(
            "Dosya Seç",
            size=12,
            color=DARK_THEME["text"],
        ),
    )

    # geri dönüş için container veriyoruz tüm elementleri burada topluyoruz.
    return ft.Container(
        margin=ft.Margin(10, 10, 10, 10),
        padding=ft.Padding(15, 15, 15, 15),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(10),
        content=ft.Row(
            controls=[
                upload_icon,
                upload_text,
                browse_button,
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        ),
    )