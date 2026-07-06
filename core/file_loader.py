import pandas as pd

#pandas kullanarak bir data frame oluşturmak için kullanılan fonskiyon bize bir dataframe döndürecek.
def load_file(filet_path:str) -> pd.DataFrame:

    #seçilen dosya yolunu anlamak için textte bulunan özellik enswith özelliği kullanıyoruz.
    #if döngümüz hangi uzantıya sahipse ona göre bir pandas okuması yapmak içindir.
    if filet_path.endswith(".csv"):
        return pd.read_csv(filet_path)

    if filet_path.endswith(".xlsx") or filet_path.endswith(".xls"):
        return pd.read_excel(filet_path)

    #raise ile bir hata fırlatıyoruz bu hatayı ileride try-except ile yakalayabiliriz
    # istediğimiz uzantılar dışında bir uzantılı dosya eklenirse eğer
    raise ValueError("Desteklenmeyen dosya tipi. Lütfen CSV veya Excel dosyası seçiniz.")