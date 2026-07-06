import pandas as pd

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    duplicates = df[df.duplicated()]
    print(duplicates)
    return df.drop_duplicates()
    #bu fonksiyonun tek amacı data frame parametre al duplicate temizle yeni dataframe döndür.

def remove_empty_rows(df: pd.DataFrame) -> pd.DataFrame:
    #df.isnull() -> hücreli true/false yapar dolu yada boş
    #.all(axis=1) satır bazında kontrol eder
    empty_rows = df[df.isnull().all(axis=1)] #silinmeden önceki boş satırları yakalar.

    print(" ---- Boş Satırlar ----")

    #empty_rows.empty -> Pandas’ta her DataFrame’in sahip olduğu bir özelliktir.
    # True → DataFrame boş. False → İçinde en az bir satır var.

    if empty_rows.empty:
        print("Boş satır bulunamadı")
    else:
        print(empty_rows)

    return df.dropna(how="all")

def remove_empty_columns(df: pd.DataFrame) -> pd.DataFrame:
    #Hatalı kod - > empty_columns = df[df.isnull().all(axis=0)] -> df[] filtrelemek için kullanılır. elde ettiğimiz sadece True/False bilgisi
    empty_columns = df.columns[df.isnull().all(axis=0)]

    print(" ---- Boş Kolonlar ---- ")

    if empty_columns.empty:
        print("Boş kolon bulunamadı")
    else:
        print(empty_columns.tolist())

    return df.dropna(axis=1, how="all")

    #df.isnull().all(axis=0) kolon bazında True/False verir.
    #df.columns[...] ise True olan kolon adlarını seçer.

def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    print("---- Kolon Adları Temizleme ----")
    old_columns = list(df.columns)

    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    print("Önce:", old_columns)
    print("Sonra:", list(df.columns))

    return df

def clean_text_spaces(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    text_columns = df.select_dtypes(include=["object", "string"]).columns

    print("---- Boşluk Temizleme ----")
    print("Temizlenen kolonlar:", list(text_columns))

    for column in text_columns:
        df[column] = df[column].str.strip()

    return df

def standardize_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    before_missing = int(df.isnull().sum().sum())

    df = df.replace(
        to_replace=[
            r"^\s*$",
            "null",
            "NULL",
            "None",
            "none",
            "N/A",
            "n/a",
            "NA",
            "na",
            "-",
        ],
        value=pd.NA,
        regex=True,
    )

    after_missing = int(df.isnull().sum().sum())

    print("---- Boş Değer Standartlaştırma ----")
    print(f"Önceki eksik değer: {before_missing}")
    print(f"Sonraki eksik değer: {after_missing}")
    print(f"Yeni standartlaştırılan değer: {after_missing - before_missing}")

    return df