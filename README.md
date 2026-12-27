# RotaGo – İstanbul Mekân Keşif ve Öneri Sistemi

## Proje Hakkında

RotaGo, kullanıcıların ilgi alanlarına, bütçelerine ve tercih ettikleri mekân türlerine göre İstanbul'da keşfedebilecekleri yerleri bulmalarını amaçlayan bir mekân keşif ve öneri sistemi projesidir.

Projenin temel amacı, kullanıcıların kişisel tercihlerine uygun mekânları filtreleyebilmelerini ve ilerleyen aşamalarda öneri sistemi aracılığıyla kendilerine uygun yeni yerler keşfedebilmelerini sağlamaktır.

## Projenin Amacı

- Kullanıcı tercihlerine göre mekânları filtrelemek.
- İlgi alanlarına uygun mekân önerileri sunmak.
- Ücret, konum ve mekân kategorisi gibi özellikleri değerlendirmek.
- İstanbul'daki farklı ilçelerde bulunan mekânları tek bir veri setinde toplamak.
- İlerleyen aşamalarda makine öğrenmesi tabanlı bir öneri sistemi geliştirmek.

## Veri Seti

Proje kapsamında İstanbul'un 7 ilçesini kapsayan özel bir mekân veri seti oluşturulmuştur.

**Veri setinin mevcut durumu:**
- Toplam mekân sayısı: 469
- İlçe sayısı: 7
- Ana kategori sayısı: 7

**Kapsanan ilçeler:**
- Beykoz
- Beyoğlu
- Beşiktaş
- Fatih
- Kadıköy
- Sarıyer
- Üsküdar

### Ana Kategoriler

1. Doğa ve Açık Hava
2. Eğlence ve Etkinlikler
3. Alışveriş
4. Kültür ve Tarih
5. Yeme ve İçme
6. Manzara ve Keşif
7. Sağlık ve Dinlenme

### Veri Setindeki Temel Özellikler

- Mekân adı ve ID
- İlçe ve adres
- Enlem ve boylam
- Kategori ve alt kategori
- Ücret düzeyi ve ücret kategorisi
- İlgi alanları
- Ulaşım seçenekleri
- Ücretsiz giriş bilgisi
- Rezervasyon durumu
- Uygun ziyaret zamanı ve mevsim
- Çalışma saatleri
- Telefon ve kaynak bilgileri

## Kullanılan Teknolojiler

- Python
- Pandas
- NumPy
- Scikit-learn
- Jupyter Notebook
- Matplotlib
- Seaborn

## Gerçekleştirilen Çalışmalar

### 1. Veri Temizleme
- Tekrarlanan mekân kayıtları tespit edilerek kaldırıldı.
- Kullanılmayacak ve büyük oranda eksik olan sütunlar değerlendirildi.
- Veri seti 470 kayıttan 469 kayda indirildi.

### 2. Kategori Düzenleme
- Ana kategoriler standartlaştırıldı.
- Alt kategoriler düzenlendi.
- Kategori isimlerindeki tutarsızlıklar giderildi.

### 3. Koordinat Verilerinin Zenginleştirilmesi
- Türkiye kültürel miras veri seti incelendi.
- İstanbul ve proje kapsamındaki ilçeler filtrelendi.
- Mekân adı ve ilçe bilgileri üzerinden eşleştirme yapıldı.
- 42 mekânın eksik koordinat bilgisi tamamlandı.

### 4. Ücret Bilgilerinin Düzenlenmesi
- Ücret bilgileri standartlaştırılarak `Ücret Kategorisi` sütunu oluşturuldu.
- Ücret bilgisi eksik olan mekânları belirlemek için `Ücret Bilgisi Eksik` sütunu eklendi.
- Eksik ücret bilgilerinin güvenilir kaynaklardan tamamlanması üzerine çalışmalar başlatıldı.
- Farklı veri kaynakları incelendi ancak yeterli ve güvenilir eşleşme sağlamayan yöntemler ana veri setine aktarılmadı.

## Mevcut Proje Durumu

Proje şu anda veri temizleme, veri analizi ve veri zenginleştirme aşamasındadır.

| İşlem | Durum |
|---|---|
| Veri setinin oluşturulması | Tamamlandı |
| Tekrarlanan kayıtların temizlenmesi | Tamamlandı |
| Ana kategorilerin düzenlenmesi | Tamamlandı |
| Koordinatların kısmen tamamlanması | Devam ediyor |
| Ücret bilgilerinin tamamlanması | Devam ediyor |
| Eksik değerlerin değerlendirilmesi | Devam ediyor |
| Kategorik değişkenlerin kodlanması | Planlanıyor |
| Özellik mühendisliği | Planlanıyor |
| Öneri modelinin geliştirilmesi | Planlanıyor |
| Web arayüzünün geliştirilmesi | Planlanıyor |

## Gelecek Çalışmalar

1. Eksik ücret bilgilerinin güvenilir kaynaklardan tamamlanması.
2. Eksik koordinat bilgilerinin araştırılması.
3. Veri setinin son kontrollerinin yapılması.
4. Kategorik değişkenlerin uygun yöntemlerle kodlanması.
5. Kullanıcı tercihlerini temsil edecek özelliklerin oluşturulması.
6. İçerik tabanlı öneri yaklaşımının geliştirilmesi.
7. Öneri sonuçlarının değerlendirilmesi.
8. Web arayüzü ve harita entegrasyonunun gerçekleştirilmesi.

## Proje Geliştirme Süreci

RotaGo, aşamalı olarak geliştirilen bir veri bilimi ve makine öğrenmesi projesidir. Öncelikli olarak veri setinin kalitesinin artırılması, ardından öneri sisteminin geliştirilmesi ve kullanıcıların erişebileceği bir arayüz oluşturulması hedeflenmektedir.
