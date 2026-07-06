import flet as ft
from ui.theme import DARK_THEME


def data_types_section(page: ft.Page, data_types: list) -> ft.Container:
    rows = []

    for item in data_types:
        rows.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(item["column"], size=11, color=DARK_THEME["text"])),
                    ft.DataCell(ft.Text(item["dtype"], size=11, color=DARK_THEME["text"])),
                    ft.DataCell(ft.Text(str(item["missing"]), size=11, color=DARK_THEME["text"])),
                    ft.DataCell(ft.Text(str(item["unique"]), size=11, color=DARK_THEME["text"])),
                ]
            )
        )

    if not rows:
        rows.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text("-", size=11, color=DARK_THEME["text"])),
                    ft.DataCell(ft.Text("-", size=11, color=DARK_THEME["text"])),
                    ft.DataCell(ft.Text("-", size=11, color=DARK_THEME["text"])),
                    ft.DataCell(ft.Text("-", size=11, color=DARK_THEME["text"])),
                ]
            )
        )

    return ft.Container(
        width= page.width,
        height= 150,
        margin=ft.Margin(10, 0, 10, 10),
        padding=ft.Padding(left=5, right=5, top=0, bottom=0),
        bgcolor=DARK_THEME["card"],
        border=ft.Border.all(1, DARK_THEME["border"]),
        border_radius=ft.BorderRadius.all(8),
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("Kolon", size=11, color=DARK_THEME["text"])),
                        ft.DataColumn(ft.Text("Tip", size=11, color=DARK_THEME["text"])),
                        ft.DataColumn(ft.Text("Null", size=11, color=DARK_THEME["text"])),
                        ft.DataColumn(ft.Text("Unique", size=11, color=DARK_THEME["text"])),
                    ],
                    width= page.width,
                    rows=rows,
                ),
            ],
        ),
    )