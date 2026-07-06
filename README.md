![]('/Users/oguzhan/Desktop/cleanflow/clean_flow_screen_shot.png')

# CleanFlow

CleanFlow, CSV ve Excel dosyalarını analiz etmek, temel veri temizleme işlemlerini yapmak ve temizlenmiş veriyi tekrar dışa aktarmak için geliştirilen bir masaüstü uygulamasıdır.

Bu proje Python, Pandas ve Flet kullanılarak geliştirilmiştir. Amaç yalnızca çalışan bir uygulama yapmak değil; aynı zamanda okunabilir, geliştirilebilir ve öğrenmeye uygun bir proje yapısı oluşturmaktır.

---

## Projenin Amacı

Veri analizi projelerinde ham veri çoğu zaman doğrudan kullanıma hazır değildir.

Bir veri dosyasında şunlar bulunabilir:

- Tekrarlı satırlar
- Eksik değerler
- Bozuk kolon adları
- Başında veya sonunda gereksiz boşluk olan metinler
- `null`, `N/A`, `None`, `-` gibi farklı biçimlerde yazılmış eksik veriler
- Tamamen boş satırlar
- Tamamen boş kolonlar

CleanFlow bu temel problemleri sade bir masaüstü arayüzü ile çözmeyi hedefler.

Kullanıcı bir CSV veya Excel dosyası yükler, veri hakkında özet bilgileri görür, temel temizleme işlemlerini yapar ve temizlenmiş veriyi tekrar CSV veya Excel olarak dışa aktarabilir.

---

## Kullanılan Teknolojiler

Bu proje aşağıdaki teknolojilerle geliştirilmiştir:

- Python
- Flet
- Pandas
- OpenPyXL

### Python

Uygulamanın ana programlama dilidir.

### Flet

Masaüstü arayüzünü oluşturmak için kullanılmıştır.

### Pandas

CSV ve Excel dosyalarını okumak, analiz etmek, temizlemek ve dışa aktarmak için kullanılmıştır.

### OpenPyXL

Excel dosyalarını dışa aktarmak için kullanılmıştır.

---

## Desteklenen Dosya Türleri

CleanFlow şu dosya formatlarını destekler:

- `.csv`
- `.xlsx`
- `.xls`

---

## Uygulamanın Genel Akışı

CleanFlow olay tabanlı çalışan bir masaüstü uygulamasıdır.

Program açıldığında önce kullanıcı arayüzü oluşturulur. Daha sonra kullanıcıdan bir işlem beklenir.

Genel akış şu şekildedir:

```
Program başlar
        │
        ▼
main.py çalışır
        │
        ▼
Flet penceresi oluşturulur
        │
        ▼
AppState oluşturulur
        │
        ▼
UI bileşenleri ekrana yerleştirilir
        │
        ▼
Kullanıcı dosya seçer
        │
        ▼
Dosya Pandas ile okunur
        │
        ▼
DataFrame oluşturulur
        │
        ▼
Summary bilgileri hesaplanır
        │
        ▼
Kolon tipleri ve değer bilgileri hesaplanır
        │
        ▼
Kullanıcı temizlik işlemleri yapar
        │
        ▼
Temizlenmiş veri dışa aktarılır
```

---

## Proje Yapısı

Proje görevlerine göre klasörlere ayrılmıştır.

```text
CleanFlow
│
├── assets
│
├── core
│   ├── app_state.py
│   ├── cleaner.py
│   ├── data_summary.py
│   ├── data_types.py
│   ├── exporter.py
│   └── file_loader.py
│
├── ui
│   ├── cleaning_actions.py
│   ├── data_types_table.py
│   ├── export_buttons.py
│   ├── header.py
│   ├── show_table_button.py
│   ├── summary_cards.py
│   ├── theme.py
│   └── upload_area.py
│
├── main.py
└── table_window.py
```

---

## Klasörlerin Görevleri

### core

`core` klasörü uygulamanın veri işleme tarafıdır.

Bu klasörde kullanıcı arayüzü kodu bulunmaz. Burada yalnızca veriyle ilgili işlemler yapılır.

Bu klasördeki dosyalar:

- Dosya okuma
- Veri özeti çıkarma
- Veri tiplerini analiz etme
- Veri temizleme
- Dışa aktarma
- Uygulama durumunu saklama

gibi görevlerden sorumludur.

Bu ayrım sayesinde arayüz kodları ile veri işleme kodları birbirine karışmaz.

---

### ui

`ui` klasörü uygulamanın kullanıcı arayüzünü oluşturan bileşenleri içerir.

Her arayüz parçası ayrı bir dosyada tutulmuştur.

Örneğin:

- Header
- Upload Area
- Summary Cards
- Data Types Table
- Cleaning Actions
- Export Buttons

Bu yapı, `main.py` dosyasının gereksiz şekilde büyümesini engeller.

---

### assets

Font ve benzeri statik dosyaların tutulduğu klasördür.

---

## AppState Nedir?

CleanFlow içerisinde uygulama boyunca saklanması gereken bazı bilgiler vardır.

Örneğin:

- Yüklenen dosyanın yolu
- Orijinal DataFrame
- Güncel DataFrame
- Summary bilgileri
- Veri tipleri bilgileri

İlk aşamada bunlar ayrı değişkenler olarak tutulabilirdi. Ancak uygulama büyüdükçe bu yapı karmaşık hale gelir.

Bu nedenle tüm uygulama durumu `AppState` isimli bir sınıfta toplanmıştır.

AppState içinde temel olarak şu bilgiler tutulur:

```
current_df
original_df
current_file_path
current_summary
current_data_types
```

### current_df

Kullanıcının üzerinde işlem yaptığı güncel DataFrame'dir.

Tüm temizleme işlemleri bu veri üzerinde yapılır.

### original_df

Yüklenen dosyanın ilk halidir.

Bu veri korunur. İleride sıfırlama veya geri alma işlemleri için kullanılabilir.

### current_file_path

Yüklenen dosyanın bilgisayardaki yoludur.

### current_summary

Summary kartlarında gösterilen bilgileri tutar.

### current_data_types

Kolon tipleri tablosunda gösterilen bilgileri tutar.

---

## original_df ve current_df Neden Ayrı?

Bu proje için önemli tasarım kararlarından biri budur.

Kullanıcı bir dosya yüklediğinde bu dosya iki farklı değişkende saklanır.

```
original_df  → dosyanın ilk hali
current_df   → temizleme işlemlerinin uygulandığı güncel hali
```

Bunun nedeni veri kaybını önlemektir.

Örneğin kullanıcı duplicate temizleme yaptıktan sonra ileride veriyi sıfırlamak isterse `original_df` kullanılabilir.

V1 içinde sıfırlama özelliği bulunmasa da bu yapı ileride geliştirme için sağlam bir temel oluşturur.

---

## Summary Kartları

Dosya yüklendiğinde kullanıcıya veri hakkında hızlı bilgi veren kartlar gösterilir.

Bu kartlar şunlardır:

### Satır Sayısı

Veri setindeki toplam satır sayısını gösterir.

Bir satır genellikle bir kayıt anlamına gelir.

### Kolon Sayısı

Veri setindeki toplam sütun sayısını gösterir.

Bir kolon genellikle bir değişkeni veya özelliği temsil eder.

### Eksik Veri

Veri setindeki toplam eksik değer sayısını gösterir.

Eksik veri olarak şunlar kabul edilir:

- NaN
- None
- pd.NA
- Boş hücreler
- Standartlaştırma işleminden sonra eksik veri kabul edilen ifadeler

Önemli not:

`Boş Değerleri Düzenle` işlemi yapıldıktan sonra eksik veri sayısı artabilir. Bu bir hata değildir. Çünkü `"null"`, `"N/A"`, `"None"`, `"-"` gibi metinler gerçek eksik veri formatına dönüştürülür.

### Duplicate

Veri setindeki tamamen aynı satırların sayısını gösterir.

Bir satırın duplicate sayılması için tüm kolonlardaki değerlerin aynı olması gerekir.

### Dosya Boyutu

Yüklenen dosyanın MB cinsinden boyutunu gösterir.

---

## Kolon Tipleri ve Değerler Tablosu

Bu bölüm, yüklenen veri setindeki kolonları analiz eder.

Her kolon için şu bilgiler gösterilir:

### Kolon

Kolonun adıdır.

### Tip

Kolonun veri tipidir.

Örneğin:

- string
- int
- float
- bool
- datetime

### Null

O kolonda kaç eksik değer olduğunu gösterir.

### Unique

O kolonda kaç farklı değer olduğunu gösterir.

Örneğin bir `city` kolonunda 10 farklı şehir varsa unique değeri 10 olur.

---

## Tablo Görüntüleme

Kullanıcı veriyi ayrı bir pencerede görüntüleyebilir.

Bu özellik `table_window.py` dosyası ile gerçekleştirilmiştir.

Tablo ayrı pencerede açılır çünkü ana ekranın sade kalması istenmiştir.

Tablo görüntüleme ekranında veri sayfa sayfa gösterilir.

Bunun nedeni büyük dosyalarda performans sorunlarını azaltmaktır.

Her sayfada belirli sayıda satır gösterilir.

Kullanıcı:

- Önceki
- Sonraki

butonları ile sayfalar arasında geçiş yapabilir.

---

## Pagination Mantığı

Pagination, büyük veriyi parçalara ayırarak göstermektir.

Örneğin veri setinde 1000 satır varsa, hepsini aynı anda ekrana basmak yerine her sayfada belirli sayıda satır gösterilir.

Bu projede tablo penceresi şu mantıkla çalışır:

```
start = current_page * PAGE_SIZE
end = start + PAGE_SIZE
page_df = df.iloc[start:end]
```

### PAGE_SIZE

Her sayfada kaç satır gösterileceğini belirler.

### current_page

Kullanıcının şu anda hangi sayfada olduğunu tutar.

### iloc

Pandas içinde satırları index numarasına göre seçmek için kullanılır.

---

## Temizleme İşlemleri

CleanFlow V1 içinde 6 temel temizleme işlemi bulunmaktadır.

### 1. Duplicate Temizle

Bu işlem tamamen aynı olan satırları temizler.

Pandas karşılığı:

```
df.drop_duplicates()
```

Varsayılan davranış olarak ilk kayıt korunur, tekrar eden kayıtlar silinir.

Örnek:

```
Ali, 25, İstanbul
Ali, 25, İstanbul
```

Bu iki satır tamamen aynıysa bir tanesi silinir, bir tanesi kalır.

Bu işlem analizde tekrar eden kayıtların etkisini azaltmak için kullanılır.

---

### 2. Kolon Adlarını Temizle

Bu işlem kolon adlarını standart hale getirir.

Yaptığı işlemler:

- Başındaki boşlukları siler
- Sonundaki boşlukları siler
- Harfleri küçük harfe çevirir
- Boşlukları `_` karakterine dönüştürür

Örnek:

```
" Customer ID "
```

şuna dönüşür:

```
customer_id
```

Bu işlem kod yazarken kolon isimleriyle çalışmayı kolaylaştırır.

---

### 3. Boşlukları Temizle

Bu işlem metin kolonlarındaki baş ve son boşlukları temizler.

Örnek:

```
"  Ali Yılmaz  "
```

şuna dönüşür:

```
"Ali Yılmaz"
```

Bu önemlidir çünkü bilgisayar için şu iki değer farklıdır:

```
"Ali"
" Ali "
```

İnsan için aynı görünse de veri analizi sırasında farklı değerler gibi algılanabilir.

---

### 4. Boş Değerleri Düzenle

Bu işlem farklı biçimlerde yazılmış eksik veri ifadelerini gerçek eksik veri formatına dönüştürür.

Örneğin:

```
"null"
"NULL"
"None"
"N/A"
"na"
"-"
""
"   "
```

bu değerler Pandas tarafında eksik veri olarak işaretlenir.

Bu işlemden sonra bu değerler `NaN` veya `pd.NA` gibi görünür.

Excel veya Numbers içinde dışa aktarıldığında bu değerler boş hücre olarak görünebilir.

Bu beklenen davranıştır.

Çünkü artık bu hücreler metin değil, gerçek eksik veri olarak kabul edilir.

---

### 5. Boş Satırları Sil

Bu işlem tamamen boş olan satırları siler.

Pandas karşılığı:

```
df.dropna(how="all")
```

Buradaki `how="all"` şu anlama gelir:

Bir satırın silinmesi için o satırdaki tüm hücrelerin boş olması gerekir.

Eğer satırda en az bir dolu hücre varsa o satır silinmez.

Bu güvenli bir yöntemdir çünkü kısmen dolu satırlar korunur.

---

### 6. Boş Kolonları Sil

Bu işlem tamamen boş olan kolonları siler.

Pandas karşılığı:

```
df.dropna(axis=1, how="all")
```

Burada `axis=1` kolonlar üzerinde işlem yapılacağını belirtir.

Bir kolonun silinmesi için o kolondaki tüm değerlerin boş olması gerekir.

Eğer kolonda en az bir dolu değer varsa kolon korunur.

---

## Export İşlemleri

CleanFlow temizlenmiş veriyi dışa aktarmayı destekler.

Desteklenen formatlar:

- CSV
- Excel

### CSV Export

Temizlenmiş veri `.csv` olarak kaydedilir.

Pandas karşılığı:

```
df.to_csv(file_path, index=False)
```

Burada `index=False` kullanılır.

Bunun sebebi Pandas'ın kendi satır indexlerini dosyaya ekstra kolon olarak yazmasını engellemektir.

### Excel Export

Temizlenmiş veri `.xlsx` olarak kaydedilir.

Pandas karşılığı:

```
df.to_excel(file_path, index=False)
```

Excel export için `openpyxl` kütüphanesi kullanılır.

---

## refresh_ui Fonksiyonu

Uygulamada veri her değiştiğinde ekrandaki bilgilerin de değişmesi gerekir.

Örneğin:

- Duplicate temizlenirse satır sayısı değişebilir.
- Boş kolon silinirse kolon sayısı değişebilir.
- Boş değerler düzenlenirse eksik veri sayısı artabilir.
- Kolon adları temizlenirse tablo başlıkları değişebilir.

Bu nedenle ortak bir `refresh_ui()` fonksiyonu oluşturulmuştur.

Bu fonksiyon:

1. Summary bilgilerini yeniden hesaplar.
2. Summary kartlarını yeniden oluşturur.
3. Veri tiplerini yeniden hesaplar.
4. Veri tipleri tablosunu yeniden oluşturur.
5. Sayfayı günceller.

Bu yapı sayesinde aynı kod her temizleme işleminde tekrar tekrar yazılmaz.

Bu, yazılım geliştirmede DRY prensibine uygundur.

DRY şu anlama gelir:

```
Don't Repeat Yourself
```

Yani aynı kodu tekrar tekrar yazma.

---

## Uyarı Sistemi

Kullanıcı dosya yüklemeden bazı işlemleri yapmaya çalışırsa uygulama uyarı gösterir.

Örneğin kullanıcı dosya yüklemeden tabloyu görüntülemeye çalışırsa:

```
Lütfen önce dosya ekleyin
```

uyarısı gösterilir.

Bu sistem, boş bir `warning_text_area` içine gerektiğinde uyarı metni eklenerek yapılmıştır.

Uyarı yokken bu alan boş kalır ve arayüzde gereksiz boşluk oluşmaz.

---

## Ayrı Pencere Mantığı

Tablo görüntüleme ana pencereden ayrı bir pencere olarak açılır.

Bunun için Python `subprocess` modülü kullanılmıştır.

Ana uygulama `table_window.py` dosyasını ayrı bir Python süreci olarak çalıştırır.

Bu sayede ana pencere kilitlenmez ve tablo ayrı pencerede görüntülenebilir.

Kullanılan yapı:

```
subprocess.Popen(
    [
        sys.executable,
        "table_window.py",
        file_path,
    ]
)
```

### subprocess

Python içinden başka bir Python dosyasını veya terminal komutunu çalıştırmak için kullanılır.

### sys.executable

Şu anda çalışan Python yorumlayıcısının yolunu verir.

Bu önemlidir çünkü ikinci pencerenin de aynı sanal ortamı kullanmasını sağlar.

### sys.argv

`table_window.py` dosyası çalıştırılırken dosya yolu argüman olarak gönderilir.

`table_window.py` içinde bu dosya yolu şöyle alınır:

```
file_path = sys.argv[1]
```

---

## Neden Core ve UI Ayrıldı?

Projede veri işleme ve arayüz kodları birbirinden ayrılmıştır.

Bunun temel sebebi kodun daha okunabilir ve geliştirilebilir olmasıdır.

Örneğin:

`core/cleaner.py` sadece veri temizleme işlemlerini bilir.

Arayüz hakkında hiçbir bilgisi yoktur.

`ui/cleaning_actions.py` ise sadece butonları oluşturur.

Pandas işlemlerini bilmez.

Bu ayrım sayesinde proje daha düzenli hale gelir.

---

## Kullanıcı Arayüzü Bölümleri

### Header

Uygulamanın üst kısmıdır.

İleride ayarlar, son dosya ve tema gibi işlemler burada yönetilebilir.

### Upload Area

Kullanıcının dosya seçmesini sağlayan alandır.

### Summary Cards

Veri hakkında hızlı bilgi veren kartlardır.

### Data Types Table

Kolon bazlı veri tipi, null ve unique bilgilerini gösterir.

### Cleaning Actions

Temizleme butonlarını içerir.

### Export Buttons

CSV ve Excel dışa aktarma butonlarını içerir.

### Show Table Button

Veriyi ayrı pencerede görüntülemek için kullanılır.

---

## V1 Kapsamı

CleanFlow V1 şu özellikleri içerir:

- CSV dosyası yükleme
- Excel dosyası yükleme
- Veri özeti çıkarma
- Veri tiplerini analiz etme
- Tabloyu ayrı pencerede görüntüleme
- Pagination
- Duplicate temizleme
- Kolon adı temizleme
- Metin boşluklarını temizleme
- Boş değerleri standartlaştırma
- Boş satırları silme
- Boş kolonları silme
- CSV export
- Excel export

---

## Sonuç

CleanFlow V1 temel veri temizleme işlemlerini sade bir masaüstü arayüzü ile gerçekleştiren bir uygulamadır.

Bu sürümde amaç karmaşık veri düzenleme özellikleri yerine güvenli ve sık kullanılan temel temizleme işlemlerini sağlamaktır.

Proje yapısı bilinçli olarak sade tutulmuştur.

Kodlar görevlerine göre ayrılmış, veri işleme ve kullanıcı arayüzü birbirinden ayrı katmanlarda konumlandırılmıştır.

Bu yapı sayesinde CleanFlow geliştirilmeye açık, okunabilir ve öğrenmesi kolay bir proje haline gelmiştir.