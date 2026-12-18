import csv
import os
import re

CSV_PATH = "../data/cardekho_dataset.csv"

# Имена колонок вашего файла. Если что-то отличается — правьте только здесь.
COLUMNS = {
    "name": "car_name",
    "brand": "brand",
    "age": "vehicle_age",        # возраст машины, лет
    "year": "year",              # если в файле есть год — используется он
    "price": "selling_price",
    "hp": "max_power",
    "fuel": "fuel_type",
}

# Колонки очищенного CSV (этот файл загружаем в DataLens)
CLEAN_FIELDS = ["brand", "age", "price", "hp", "fuel", "price_per_hp"]


def to_number(value):
    """'140 bhp' -> 140.0, '88.50' -> 88.5. Иначе None."""
    if value is None:
        return None
    cleaned = re.sub(r"[^\d.]", "", str(value))
    if not cleaned or cleaned == ".":
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def read_raw_rows(path):
    """Читает CSV в словари. Пропускает служебную строку 'fields', если есть."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        first = next(reader, None)
        if first is None:
            return []
        cells = [c.strip().lower() for c in first]
        if "fields" in cells:
            header_row = next(reader, None)
            if header_row is None:
                return []
        else:
            header_row = first
        header = [c.strip() for c in header_row]
        return [dict(zip(header, raw)) for raw in reader if len(raw) == len(header)]


def extract_brand(row):
    """Берёт brand из колонки, а если её нет — первое слово из car_name."""
    brand = (row.get(COLUMNS["brand"]) or "").strip()
    if brand:
        return brand
    name = (row.get(COLUMNS["name"]) or "").strip()
    return name.split()[0] if name else None


def clean_row(row):
    """Проверяет строку и возвращает словарь или None, если строка мусорная."""
    price = to_number(row.get(COLUMNS["price"]))
    hp = to_number(row.get(COLUMNS["hp"]))
    age = to_number(row.get(COLUMNS["age"]))
    year = to_number(row.get(COLUMNS["year"])) if row.get(COLUMNS["year"]) else None
    brand = extract_brand(row)

    if not (brand and price and hp and age is not None):
        return None
    if price < 10_000 or hp < 20:            # цена 0, мощность 0 — мусор
        return None
    if not (0 <= age <= 60):                 # защита от странных возрастов
        return None

    return {
        "brand": brand,
        "age": int(age),                     # сколько лет машине
        "year": int(year) if year else None, # год, если он есть в файле
        "price": price,
        "hp": hp,
        "fuel": (row.get(COLUMNS["fuel"]) or "").strip() or None,
        "price_per_hp": round(price / hp, 2),  # пункт 6: формула из двух колонок
    }


def load_and_clean(path=CSV_PATH):
    return [r for r in (clean_row(row) for row in read_raw_rows(path)) if r]


def save_clean_csv(rows, path="data/clean_source.csv"):
    """Чистый CSV для DataLens: без 'fields', без 'bhp', с числами."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)  # создаём папку, если её нет
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CLEAN_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return path

if __name__ == "__main__":
    raw = read_raw_rows(CSV_PATH)
    data = load_and_clean(CSV_PATH)
    print(f"Сырых строк: {len(raw)}, валидных: {len(data)}")
    if data:
        save_clean_csv(data)
        print("Очищенный CSV сохранён: data/clean_source.csv")
        print("Пример:", data[0])