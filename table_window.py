import sys
import flet as ft

from ui.theme import DARK_THEME
from core.file_loader import load_file

#Dosya yolunu al
#Dosyayı pandas ile oku
#Tablo penceresi aç
#Veriyi sayfa sayfa göster


PAGE_SIZE = 13


def table_window(page: ft.Page):
    file_path = sys.argv[1]
    df = load_file(file_path)

    current_page = {"value": 0}

    page.title = "CleanFlow - Tablo"
    page.window.width = 1000
    page.window.height = 800
    page.window.min_height = 800
    page.bgcolor = DARK_THEME["bg"]
    page.padding = ft.Padding.all(10)

    table_area = ft.Row(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
    page_text = ft.Text(color=DARK_THEME["text"], size=12)

    def build_table():
        start = current_page["value"] * PAGE_SIZE
        end = start + PAGE_SIZE

        page_df = df.iloc[start:end]

        columns = [
            ft.DataColumn(
                ft.Text(str(col), size=11, color=DARK_THEME["text"])
            )
            for col in page_df.columns
        ]

        rows = []
        for _, row in page_df.iterrows():
            rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(
                            ft.Text(str(value), size=10, color=DARK_THEME["text"])
                        )
                        for value in row
                    ]
                )
            )

        return ft.DataTable(
            columns=columns,
            rows=rows,
        )

    def refresh_table():
        table_area.controls.clear()
        table_area.controls.append(build_table())

        total_pages = max(1, (len(df) + PAGE_SIZE - 1) // PAGE_SIZE)

        page_text.value = f"Sayfa {current_page['value'] + 1} / {total_pages}"

        prev_button.disabled = current_page["value"] == 0
        next_button.disabled = (
                current_page["value"] >= total_pages - 1
        )

        page.update()

    def previous_page(e):
        if current_page["value"] > 0:
            current_page["value"] -= 1
            refresh_table()

    def next_page(e):
        total_pages = max(1, (len(df) + PAGE_SIZE - 1) // PAGE_SIZE)

        if current_page["value"] < total_pages - 1:
            current_page["value"] += 1
            refresh_table()

    prev_button = ft.TextButton(
        "Önceki",
        on_click=previous_page,
    )

    next_button = ft.TextButton(
        "Sonraki",
        on_click=next_page,
    )

    page.add(
        ft.Column(
            controls=[
                ft.Text(
                    f"{len(df)} satır / {len(df.columns)} kolon",
                    size=13,
                    color=DARK_THEME["text"],
                ),
                ft.Container(
                    content=table_area,
                    expand=True,

                ),
                ft.Row(
                    controls=[
                        prev_button,
                        page_text,
                        next_button,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            expand=True,
        )
    )

    refresh_table()


ft.run(table_window, assets_dir="assets")