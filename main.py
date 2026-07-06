import flet as ft
from ui.theme import DARK_THEME
from ui.header import header
from ui.upload_area import upload_area
from ui.summary_cards import summary_cards
from ui.data_types_table import data_types_section
from ui.show_table_button import show_table_button
from ui.cleaning_actions import cleaning_actions
from ui.export_buttons import export_buttons
from core.file_loader import load_file
from core.data_summary import get_data_summary
from core.data_types import get_data_types
from core.app_state import AppState
from core.cleaner import remove_duplicates, remove_empty_rows, remove_empty_columns, clean_column_names,clean_text_spaces,standardize_missing_values
from core.exporter import export_excel,export_csv
from pathlib import Path


import subprocess
import sys



def main(page: ft.Page):

    #Pencere Ayarlarını bu kısımdan yapıyoruz.
    page.title = "Clean Flow"
    page.window.width = 620
    page.window.min_width = 620
    page.window.height = 830
    page.window.min_height = 830

    #Uygulamada Belirlenen Global Font
    page.fonts = {
        "Rubik": "fonts/Rubik-Regular.ttf",
    }
    page.theme = ft.Theme(
        font_family="Rubik",
    )
    page.padding = ft.Padding(0)
    page.spacing = 0
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = DARK_THEME["bg"]

    state = AppState()

    warning_text = ft.Text(
        "Lütfen önce dosya ekleyin",
        size=12,
        color="#D96C6C",
        margin=ft.Margin(10,0,0,10),
    )

    def show_warning(message: str = "Lütfen önce dosya ekleyin"):
        warning_text.value = message
        warning_text_area.controls.clear()
        warning_text_area.controls.append(warning_text)
        page.update()

    def clear_warning():
        warning_text_area.controls.clear()
        page.update()

    #filepicker için yazılmış asycn fonksiyon amacımız dosya seçilene kadar fonskiyonun beklemesi
    async def pick_file(e):
        files = await ft.FilePicker().pick_files(
            #çoklu dosya seçimini engelle
            allow_multiple=False,
            # kabul edilen dosya uzantılarını seç liste olarak veriyoruz
            allowed_extensions=["csv", "xlsx","xls"],
        )

        #eğer files varsa yani dosya seçildi ise
        if files:
            clear_warning()

            file_path = files[0].path #path yani dosya yolunu almak için
            df = load_file(file_path) #load file pandas ile read yani dosya okuma fonksiyonun istediği parametreyi vermek için
            print(df.head())

            state.current_file_path = file_path
            state.original_df = df.copy()
            state.current_df = df.copy()

            refresh_ui()

    #Duplicate ve diğer temizleme işlemlerinden sonra amacımız summary ve data_types alanlarının yeni haliyle çizebilmek.
    def refresh_ui():
        state.current_summary = get_data_summary(
            state.current_df,
            state.current_file_path,
        )

        summary_area.controls.clear()
        summary_area.controls.append(
            summary_cards(page, state.current_summary)
        )

        state.current_data_types = get_data_types(state.current_df)

        data_types_area.controls.clear()
        data_types_area.controls.append(
            data_types_section(page, state.current_data_types)
        )

        page.update()

    def clean_duplicates(e):
        if state.current_df is None:
            show_warning()
            return

        state.current_df = remove_duplicates(state.current_df)
        refresh_ui()

    def clean_empty_rows(e):
        if state.current_df is None:
            show_warning()
            return
        state.current_df = remove_empty_rows(state.current_df)
        refresh_ui()

    def clean_empty_columns(e):
        if state.current_df is None:
            show_warning()
            return
        state.current_df = remove_empty_columns(state.current_df)
        refresh_ui()

    def clean_columns(e):
        if state.current_df is None:
            show_warning()
            return

        state.current_df = clean_column_names(state.current_df)
        refresh_ui()

    def clean_spaces(e):
        if state.current_df is None:
            show_warning()
            return

        state.current_df = clean_text_spaces(state.current_df)
        refresh_ui()

    def clean_missing_values(e):
        if state.current_df is None:
            show_warning()
            return

        state.current_df = standardize_missing_values(state.current_df)
        refresh_ui()
        print(state.current_df["notes"].head(20))

    async def save_csv(e):
        if state.current_df is None:
            show_warning()
            return

        files = await ft.FilePicker().save_file(
            file_name="cleanflow_output.csv",
            allowed_extensions=["csv"],
        )

        if files:
            export_csv(state.current_df, files)
            print("CSV kaydedildi:", files)

    async def save_excel(e):
        if state.current_df is None:
            show_warning()
            return

        files = await ft.FilePicker().save_file(
            file_name="cleanflow_output.xlsx",
            allowed_extensions=["xlsx"],
        )

        if files:
            export_excel(state.current_df, files)
            print("Excel kaydedildi:", files)


    def open_table_window(e):
        #dosya yolu var mı onu doğrluyoruz eğer yoksa uyarı hatasını basıyoruz.
        if state.current_file_path is None:
            show_warning()
            return
        clear_warning()

        preview_path = Path("temp") / "preview.csv"
        preview_path.parent.mkdir(exist_ok=True)
        state.current_df.to_csv(preview_path, index=False)

        #subprocess, Python içinden başka bir Python dosyası veya terminal komutu çalıştırmayı sağlar.
        #Ayrı bir Python süreci başlat
        #table_window.py dosyasını çalıştır
        #Yanına seçilen dosya yolunu argüman olarak gönder
        subprocess.Popen(
            [
                sys.executable,
                "table_window.py",
                str(preview_path),
            ]
        )

    #Summary are yazmamızın sebebi şu ; page.add bir kere çalışıyor.
    # biz programı çalıştırdığımızda bizim dosya seçmemizi beklemiyor.
    # Bunedenle daha sonrasında page.add içinde tekrar güncelleme yapabilmek adına bir referans noktası oluşturuyoruz.
    # Burayı güncellediğimizde otomatik olarak page.add içide güncellenmiş oluyor
    # aksi durumda dosya seçildiği anda güncellemek için farklı bir fonskiyon daha yazmamız veya
    # summary cards içinde değişiklik yapmamız gerekir.
    summary_area = ft.Column(
        controls=[
            summary_cards(page, state.current_summary),
        ],
        spacing=0,
    )

    #tabloyu page.add çalıştıktan sonra güncellemek için referansımız
    data_types_area = ft.Column(
        controls=[
            data_types_section(page, state.current_data_types)
        ],
        spacing=0,
    )

    warning_text_area = ft.Column(
        controls=[]
    )

    #Pencere içinde olmasını istediklerimizi buradan ekliyoruz. page.add( elementler )
    page.add(
        ft.Column(
            controls=[
                #en üstteki ayarlar son dosya ve tema butonu için.
                header(page),

                # section yazısı "Veri Yükle".
                ft.Text(
                  "Veri Yükle",
                    size=12,
                    margin=ft.Margin(10,0,0,0),
                    color=DARK_THEME["text"],
                ),

                upload_area(page,pick_file),

                # section yazısı "Veri Hakkında".
                ft.Text(
                    "Veri Hakkında",
                    size=12,
                    margin=ft.Margin(10, 0, 0, 10),
                    color=DARK_THEME["text"],
                ),

                # Tablo hakkında kısa bilgiler barındıran kartlar.
                summary_area,

                # section yazısı "Veri Hakkında".
                ft.Text(
                    "Kolon Tipleri ve Değerler",
                    size=12,
                    margin=ft.Margin(10, 0, 0, 10),
                    color=DARK_THEME["text"],
                ),
                # datada bulunan veri tipleri için ufak bir tablo columns görebilmek için.
                data_types_area,

                # tüm tabloyu büyük bir pencere görüntülemek adına button.
                show_table_button(page, open_table_window),
                warning_text_area,

                ft.Text(
                    "Temizleme İşlemleri",
                    size=12,
                    margin=ft.Margin(10, 0, 0, 10),
                    color=DARK_THEME["text"],
                ),

                # tablodaki basit temizleme işlemlerini yapacak temizleme butonları.
                cleaning_actions(
                    page,
                    clean_duplicates,
                    clean_columns,
                    clean_spaces,
                    clean_missing_values,
                    clean_empty_rows,
                    clean_empty_columns,
                ),

                ft.Text(
                    "Dosya Dışa Aktarma",
                    size=12,
                    margin=ft.Margin(10, 0, 0, 10),
                    color=DARK_THEME["text"],
                ),

                # temizlenmiş tabloyu çıktı alabilmek adına sonrasında pandas export bağlanacak.
                export_buttons(page,save_csv,save_excel),
            ],
            spacing=0,
            expand=True,
        )
    )

#Pencereyi başlatıp sabit olarak ekranda tutmak için uygulamanın çalışması adına.
ft.run(main, assets_dir="assets")