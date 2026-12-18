import os
from collections import defaultdict

import numpy as np
import matplotlib
matplotlib.use("Agg")  # сохраняем графики без окна
import matplotlib.pyplot as plt

from load_data import load_and_clean

os.makedirs("results", exist_ok=True)
os.makedirs("charts", exist_ok=True)


# ---------- Расчётные функции ----------

def total(rows, field):
    """Сумма по полю field для списка словарей."""
    return sum(r[field] for r in rows)


def average(rows, field):
    """Среднее по полю field для списка словарей."""
    return total(rows, field) / len(rows) if rows else 0


def average_values(values):
    """Среднее по готовому списку чисел."""
    return sum(values) / len(values) if values else 0


def averages_by_category(rows, category, field):
    """Среднее значение field для каждой категории."""
    sums, counts = defaultdict(float), defaultdict(int)
    for r in rows:
        sums[r[category]] += r[field]
        counts[r[category]] += 1
    return {cat: sums[cat] / counts[cat] for cat in sums}


def top_category(rows, category, field):
    """Пункт 3: категория с самым большим средним значением."""
    avgs = averages_by_category(rows, category, field)
    best = max(avgs, key=avgs.get)
    return best, avgs[best]


def values_by_age(rows, field):
    """Пункт 4: среднее значение по возрасту машины (понятный порядок)."""
    buckets = defaultdict(list)
    for r in rows:
        buckets[r["age"]].append(r[field])
    return {age: average_values(vals) for age, vals in sorted(buckets.items())}


def compare_groups(rows, category, field, name_a, name_b):
    """Пункт 5: сравнение двух групп."""
    a = [r[field] for r in rows if r[category] == name_a]
    b = [r[field] for r in rows if r[category] == name_b]
    return average_values(a), average_values(b), len(a), len(b)


# ---------- NumPy-блок (его объясняете на защите) ----------

def numpy_block(rows):
    prices = np.array([r["price"] for r in rows])

    print("--- NumPy ---")
    print("prices.shape:", prices.shape)
    print(f"среднее: {prices.mean():,.0f}, максимум: {prices.max():,.0f}")

    above_average = prices[prices > prices.mean()]  # булева маска
    print("значений выше среднего:", len(above_average))

    # Таблица из двух числовых столбцов: мощность и цена
    table = np.array([[r["hp"], r["price"]] for r in rows])
    print("table.shape:", table.shape)
    print("первые 3 строки, 2 столбца:\n", table[:3, :2])
    print("---")
    return prices


# ---------- Графики ----------

def _save(fig, name):
    fig.savefig(f"charts/{name}", dpi=160, bbox_inches="tight")
    plt.close(fig)


def chart_line(by_age):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(list(by_age.keys()), list(by_age.values()), marker="o")
    ax.set_title("Средняя цена в зависимости от возраста машины")
    ax.set_xlabel("Возраст, лет")
    ax.set_ylabel("Средняя цена, рупий")
    ax.grid(alpha=0.3)
    _save(fig, "line_by_age.png")


def chart_bar(rows, top_n=10):
    avgs = averages_by_category(rows, "brand", "price")
    top = sorted(avgs.items(), key=lambda x: x[1], reverse=True)[:top_n]
    names = [t[0] for t in top]
    values = [t[1] for t in top]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(names, values)
    ax.set_title(f"Топ-{top_n} марок по средней цене")
    ax.set_xlabel("Марка")
    ax.set_ylabel("Средняя цена, рупий")
    ax.set_ylim(bottom=0)  # числовая ось начинается с нуля — требование задания
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    _save(fig, "bar_by_brand.png")


def chart_hist(prices):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(prices, bins=30, edgecolor="white")
    ax.set_title("Распределение цен автомобилей")
    ax.set_xlabel("Цена, рупий")
    ax.set_ylabel("Число машин")
    _save(fig, "hist_prices.png")


def chart_scatter(rows):
    hp = [r["hp"] for r in rows]
    price = [r["price"] for r in rows]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(hp, price, s=10, alpha=0.4)
    ax.set_title("Связь мощности и цены")
    ax.set_xlabel("Мощность, л.с.")
    ax.set_ylabel("Цена, рупий")
    ax.grid(alpha=0.3)
    _save(fig, "scatter_hp_price.png")


# ---------- Запуск ----------

def fmt(n):
    """Число с пробелами вместо разрядов: 1 250 000."""
    return f"{n:,.0f}".replace(",", " ")


def main():
    rows = load_and_clean("../data/cardekho_dataset.csv")
    if not rows:
        raise SystemExit("Данные не загрузились — проверьте путь и имена колонок.")

    prices = numpy_block(rows)

    top_brand, top_price = top_category(rows, "brand", "price")
    by_age = values_by_age(rows, "price")
    best_age = max(by_age, key=by_age.get)          # возраст с самой высокой средней ценой
    worst_age = min(by_age, key=by_age.get)         # возраст с самой низкой средней ценой

    fuel_a, fuel_b = "Petrol", "Diesel"
    avg_a, avg_b, n_a, n_b = compare_groups(rows, "fuel", "price", fuel_a, fuel_b)

    answers = [
        f"Строк валидных данных: {len(rows)}",
        f"Средняя цена автомобиля: {fmt(average(rows, 'price'))} рупий",
        f"Самая дорогая марка по средней цене: {top_brand} ({fmt(top_price)} рупий)",
        f"Возраст с самой высокой средней ценой: {best_age} лет "
        f"({fmt(by_age[best_age])} рупий); с самой низкой: {worst_age} лет "
        f"({fmt(by_age[worst_age])} рупий)",
        f"Средняя цена {fuel_a}: {fmt(avg_a)} рупий ({n_a} машин); "
        f"{fuel_b}: {fmt(avg_b)} рупий ({n_b} машин)",
        f"Средняя цена за одну лошадиную силу: {average(rows, 'price_per_hp'):.0f} рупий/л.с.",
    ]

    print("\n--- Результаты ---")
    for line in answers:
        print(line)
    with open("../results/answers.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(answers) + "\n")
    print("\nЗаписано в results/answers.txt")

    chart_line(by_age)
    chart_bar(rows)
    chart_hist(prices)
    chart_scatter(rows)
    print("Графики сохранены в charts/")


if __name__ == "__main__":
    main()
