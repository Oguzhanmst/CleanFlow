import pandas as pd
import os

def get_data_summary(df:pd.DataFrame,file_path:str) -> dict:

    #shape bize bir tuple döndürüyor çıktısı örnek olarak (1534,18)
    # burdaki ilk objeyi yani 0 indexi olanı rows indexi 1 olanı columns olarak veriyor
    rows, columns = df.shape


    #Burada ise df üzerinde işlemler yapıyoruz ve bir dicte aktarıyoruz.
    summary = {
        "rows": rows,
        "columns": columns,
        "missing_values": int(df.isnull().sum().sum()), #isnull bize true false döndürüyor sum verince kolon bazlo toplar tekrar sum verdiğimizde kolonları toplayıp toplam eksik sayıyı verir.
        "duplicate_values": int(df.duplicated().sum()),
        "file_size": round(os.path.getsize(file_path) / 1024 / 1024, 2),
    }

    return summary