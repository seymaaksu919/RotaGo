import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent
data_path = project_root / "data" / "processed" / "istanbul_gezi_ve_mekan_veri_seti_yeni.csv"
df = pd.read_csv(data_path, encoding="utf-8-sig")

# Veri setinin boyutu
print("Veri seti boyutu:", df.shape)

# Eksik veri sayıları
eksik_sayisi = df.isnull().sum()

# Eksik veri yüzdeleri
eksik_yuzdesi = (df.isnull().mean() * 100).round(2)

eksik_analizi = pd.DataFrame({
    "Eksik Veri Sayısı": eksik_sayisi,
    "Eksik Veri Yüzdesi": eksik_yuzdesi
})

print(eksik_analizi.sort_values(
    by="Eksik Veri Yüzdesi",
    ascending=False
))

# Tamamen boş olan sütunları sil
sil_cols = [
    "Ortalama Ziyaret Süresi (Dakika)",
    "Evcil Hayvana Uygunluk",
    "Romantik Ziyarete Uygunluk"
]

df.drop(columns=sil_cols, inplace=True)

# Yeni veri setini kontrol et
print("Yeni veri seti boyutu:", df.shape)

# Eksik veri sayılarını tekrar hesapla
eksik_veriler = pd.DataFrame({
    "Eksik Veri Sayısı": df.isnull().sum(),
    "Eksik Veri Yüzdesi": (df.isnull().mean() * 100).round(2)
})

print(eksik_veriler.sort_values(
    by="Eksik Veri Yüzdesi", ascending=False
))
# Eksik koordinata sahip mekânları listele
eksik_koordinat = df[
    df["Enlem"].isnull() | df["Boylam"].isnull()
]

print(eksik_koordinat[
    ["Mekân Adı", "İlçe", "Adres", "Enlem", "Boylam"]
].to_string(index=False))
# Veri setinin genel durumunu kontrol et
print("Veri seti boyutu:", df.shape)

print("\nEnlem dolu kayıt:", df["Enlem"].notna().sum())
print("Boylam dolu kayıt:", df["Boylam"].notna().sum())

print(df.columns)

print(df["Durum / Not"].dropna().unique()[:30])
# Mekân ID tekrar kontrolü
print("Tekrarlanan Mekân ID sayısı:",
      df["Mekân ID"].duplicated().sum())

# Mekân adı tekrar kontrolü
print("Tekrarlanan Mekân Adı sayısı:",
      df["Mekân Adı"].duplicated().sum())

# Aynı ilçede aynı isimli mekânlar
tekrarlar = df[
    df.duplicated(
        subset=["İlçe", "Mekân Adı"],
        keep=False
    )
]

print("\nAynı ilçede tekrarlanan mekânlar:")
print(tekrarlar[["Mekân ID", "İlçe", "Mekân Adı"]])
# Tekrarlanan iki kaydı karşılaştır
karsilastir = df[
    df["Mekân Adı"] == "Büyükdere Atatürk Fidanlığı"
]

sutunlar = [
    "Mekân ID",
    "İlçe",
    "Mekân Adı",
    "Kategori",
    "Alt Kategori",
    "Adres",
    "Açıklama",
    "Ücret Düzeyi",
    "Veri Kaynağı",
    "Kaynak Bağlantısı"
]

print(karsilastir[sutunlar].T)
# SR038 kaydını kaldır
df = df[df["Mekân ID"] != "SR038"]

# Tekrar kontrolü
print("Yeni veri seti boyutu:", df.shape)

print("Tekrarlanan Mekân ID:",
      df["Mekân ID"].duplicated().sum())

print("Tekrarlanan mekân adı:",
      df["Mekân Adı"].duplicated().sum())

# Sütunların veri türlerini incele
print(df.dtypes)

print("\nVeri setinin genel bilgileri:")
df.info()
# Son Kontrol Tarihi örnekleri
print("TARİH ÖRNEKLERİ:")
print(df["Son Kontrol Tarihi"].head(15).to_string(index=False))

# Yorum Sayısı örnekleri
print("\nYORUM SAYISI ÖRNEKLERİ:")
print(df["Yorum Sayısı"].dropna().head(15).to_string(index=False))

# Tam sayı olmayan yorum sayıları
print("\nTam sayı olmayan yorum sayısı kayıtları:")
print(
    df.loc[
        df["Yorum Sayısı"].notna() &
        (df["Yorum Sayısı"] % 1 != 0),
        ["Mekân Adı", "Yorum Sayısı"]
    ]
)