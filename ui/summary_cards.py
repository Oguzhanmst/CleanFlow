import flet as ft
from ui.theme import DARK_THEME

#Özet kartlarını tek bir kart olarak tanımlayarak her karta aynı özellikleri atıyoruz parametlere kart içeriği için.
def summary_card(title: str, value: str) -> ft.Container:
    return ft.Container(
        expand=True,
        padding=ft.Padding.all(15),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(8),
        content=ft.Column(
            spacing=4,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    title,
                    size=12,
                    color=DARK_THEME["text"],
                ),
                ft.Text(
                    value,
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=DARK_THEME["text"],
                ),
            ],
        ),
    )


def summary_cards(page: ft.Page, summary_data: dict) -> ft.Container:
    #kart içeriğinde olmasını istediğimiz özellikler.
    #İlerleyen süreçte kart eklemek istersek bu listeye bir obje daha eklemek yeterli olacaktır.
    cards_data = [
        ("Satır Sayısı", str(summary_data["rows"])),
        ("Kolon Sayısı", str(summary_data["columns"])),
        ("Eksik Veri", str(summary_data["missing_values"])),
        ("Duplicate", str(summary_data["duplicate_values"])),
        ("Boyut", f"{summary_data["file_size"]} MB"),
    ]

    #burada kartları tek tek oluşturmak adına bir for döngüsü yapıyoruz.
    #cards listemiz aslında her cart objesini yani bir "container" tutacak.
    cards = []

    for title, value in cards_data:
        cards.append(summary_card(title, value))

    return ft.Container(
        margin=ft.Margin(10, 0, 10, 10),
        content=ft.Row(
            controls=cards, #controls içerisine cards listesini veriyoruz yani containerleri
            spacing=8,
            expand=True,
        ),
    )