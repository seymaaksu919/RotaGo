import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


CSV_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "raw"
    / "istanbul_gezi_ve_mekan_veri_seti.csv"
)
USER_AGENT = "RotaGo-OSM-pilot/1.0"


def main():
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        first_place = next(reader, None)

    if first_place is None:
        raise ValueError("CSV dosyasında mekân kaydı bulunamadı.")

    query = (
        f"{first_place['Mekân Adı']}, {first_place['İlçe']}, "
        f"{first_place['Şehir']}, Türkiye"
    )
    params = urlencode(
        {
            "q": query,
            "format": "jsonv2",
            "addressdetails": 1,
            "extratags": 1,
            "limit": 5,
        }
    )
    request = Request(
        f"https://nominatim.openstreetmap.org/search?{params}",
        headers={"User-Agent": USER_AGENT},
    )

    with urlopen(request, timeout=30) as response:
        results = json.load(response)

    print(f"Arama: {query}")
    if not results:
        print("Eşleşme bulunamadı.")
        return

    print(f"Aday sayısı: {len(results)}")
    for number, result in enumerate(results, start=1):
        print(f"\nAday {number}")
        print(f"Ad: {result.get('name') or result.get('display_name')}")
        print(f"Adres: {result.get('display_name')}")
        print(f"Enlem: {result.get('lat')}")
        print(f"Boylam: {result.get('lon')}")
        print(f"OSM türü/ID: {result.get('osm_type')}/{result.get('osm_id')}")
        print(
            "importance (sıralama değeri; kesin eşleşme skoru değildir): "
            f"{result.get('importance')}"
        )
        extra_tags = result.get("extratags") or {}
        for tag in (
            "phone",
            "contact:phone",
            "opening_hours",
            "website",
            "contact:website",
        ):
            if extra_tags.get(tag):
                print(f"{tag}: {extra_tags[tag]}")


if __name__ == "__main__":
    main()
