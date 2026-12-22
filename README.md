# RotaGo

RotaGo, İstanbul'da yaşayan veya şehri ziyaret eden kişilerin ilgi alanlarına ve tercihlerine göre gezi noktaları keşfetmesine yardımcı olmayı amaçlayan bir projedir.

## Proje durumu

Proje şu anda veri analizi ve veri hazırlama aşamasındadır. Henüz web uygulaması, API, veritabanı bağlantısı, harita arayüzü veya öneri modeli uygulanmamıştır.

Mevcut yerel veri dosyaları 470 mekân ve İstanbul'un yedi ilçesini kapsamaktadır. Veri dosyaları kaynak/lisans koşulları ve değişikliklerin yanlışlıkla yayımlanmaması için Git'e eklenmez.

## Geliştirme ortamı

- Python 3.11 veya üzeri
- Pandas

Windows'ta sanal ortam oluşturup bağımlılıkları kurmak için:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Veri analizi betiği:

```powershell
$env:PYTHONIOENCODING = "utf-8"
python .\eksik_veri_analizi.py
```

Betiğin kullandığı CSV dosyaları `data/raw/` ve `data/processed/` altında yerel olarak bulunmalıdır. Betik analiz sonuçlarını terminale yazdırır; CSV dosyalarını güncellemez.

## Klasör yapısı

```text
data/
  raw/          Değiştirilmemiş kaynak veri (yerel, Git dışında)
  processed/    Analiz/temizleme için çalışma kopyaları (yerel, Git dışında)
notebooks/      Keşifsel analiz not defterleri
src/
  domain/       İş alanı kavramları ve kuralları
  application/  Uygulama senaryoları
  infrastructure/ Dosya, veri kaynağı ve dış servis adaptörleri
  api/          İleride eklenecek HTTP/API katmanı
tests/          Otomatik testler
```

Boş klasörlerde henüz uygulama kodu bulunmaması bilinçli bir tercihtir; ihtiyaç doğdukça aşamalı olarak geliştirilecektir. Mevcut analiz betikleri şimdilik proje kökünde tutulmuştur.

## Veri ve kaynak kullanımı

Veri dosyalarını GitHub'a göndermeyin. Kaynak, lisans ve son kontrol bilgilerini veriyle birlikte takip edin. OpenStreetMap verisi kullanılırsa atıf ve ODbL koşullarına uyulmalıdır: <https://www.openstreetmap.org/copyright>.

`osm_pilot.py` yalnızca tek mekân için hazırlanmış bir bağlantı denemesidir; toplu veya periyodik sorgu aracı değildir. Güncel kaynak kullanım koşulları izlenmelidir.

## Git iş akışı

Yeni bir iş için `feat/data-analysis` gibi açıklayıcı bir feature branch açın. Commit başlıklarında Conventional Commits önekleri kullanın: `feat:`, `fix:`, `docs:`, `chore:`, `test:` veya `refactor:`.
