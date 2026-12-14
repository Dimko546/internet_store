
from load_data import load_data
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np



BASE_DIR = Path(__file__).resolve().parent.parent
RESULT_FILE = BASE_DIR / "results" / "answers.txt"


def calculate_total_sales(data):
    total = sum(row["sales"] for row in data)
    return total


def calculate_average_sales(data):
    total = calculate_total_sales(data)
    average = total / len(data)
    return average


def sales_by_category(data):
    categories = {}

    for row in data:
        category = row["category"]
        sales = row["sales"]

        if category not in categories:
            categories[category] = 0

        categories[category] += sales

    return categories


def sales_by_month(data):
    months = {}

    for row in data:
        month = row["order_date"].strftime("%Y-%m")
        sales = row["sales"]

        if month not in months:
            months[month] = 0

        months[month] += sales

    return dict(sorted(months.items()))


def compare_cities(data, city1, city2):
    result = {city1: 0, city2: 0}

    for row in data:
        city = row["city"]

        if city in result:
            result[city] += row["sales"]

    return result


def calculate_revenue(data):
    revenues = []

    for row in data:
        revenue = row["quantity"] * row["unit_price"]
        revenues.append(revenue)

    average_revenue = sum(revenues) / len(revenues)

    return revenues, average_revenue


def numpy_analysis(data):
    values = np.array([row["sales"] for row in data])

    print("\n--- АНАЛИЗ NUMPY ---")

    print("Форма массива:", values.shape)

    print("Средние продажи:", values.mean())
    print("Максимальные продажи:", values.max())

    above_average = values[values > values.mean()]

    print("Количество значений выше среднего:", len(above_average))

    table = np.array([
        [row["quantity"], row["unit_price"]]
        for row in data
    ])

    print("\nТаблица NumPy:")
    print("Форма таблицы:", table.shape)

    print("Первые три строки:")
    print(table[:3, :2])


def create_charts(data):

    charts_dir = BASE_DIR / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    # ---------------------------------
    # ГРАФИК 1. Продажи по месяцам
    # ---------------------------------

    months = sales_by_month(data)

    fig, ax = plt.subplots()

    ax.plot(
        list(months.keys()),
        list(months.values()),
        marker="o"
    )

    ax.set_title("Продажи по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Продажи")

    plt.xticks(rotation=45, ha="right")

    fig.tight_layout()

    fig.savefig(
        charts_dir / "by_month.png",
        dpi=160,
        bbox_inches="tight"
    )

    plt.close(fig)

    # ---------------------------------
    # ГРАФИК 2. Продажи по категориям
    # ---------------------------------

    categories = sales_by_category(data)

    fig, ax = plt.subplots()

    ax.bar(
        list(categories.keys()),
        list(categories.values())
    )

    ax.set_title("Продажи по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Продажи")

    ax.set_ylim(bottom=0)

    fig.tight_layout()

    fig.savefig(
        charts_dir / "by_category.png",
        dpi=160,
        bbox_inches="tight"
    )

    plt.close(fig)

    # ---------------------------------
    # ГРАФИК 3. Распределение продаж
    # ---------------------------------

    values = [row["sales"] for row in data]

    fig, ax = plt.subplots()

    ax.hist(values, bins=20, edgecolor="black")

    ax.set_title("Распределение сумм продаж")
    ax.set_xlabel("Сумма продаж")
    ax.set_ylabel("Количество заказов")

    fig.tight_layout()

    fig.savefig(
        charts_dir / "distribution.png",
        dpi=160,
        bbox_inches="tight"
    )

    plt.close(fig)

    # ---------------------------------
    # ГРАФИК 4. Цена и количество
    # ---------------------------------

    quantities = [row["quantity"] for row in data]
    prices = [row["unit_price"] for row in data]

    fig, ax = plt.subplots()

    ax.scatter(quantities, prices)

    ax.set_title("Зависимость цены от количества")
    ax.set_xlabel("Количество товаров")
    ax.set_ylabel("Цена за единицу")

    fig.tight_layout()

    fig.savefig(
        charts_dir / "scatter.png",
        dpi=160,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("\nВсе четыре графика успешно сохранены!")



def save_results(text):
    RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(RESULT_FILE, "w", encoding="utf-8") as file:
        file.write(text)



def main():
    data = load_data()

    numpy_analysis(data)

    create_charts(data)

    total_sales = calculate_total_sales(data)
    average_sales = calculate_average_sales(data)

    categories = sales_by_category(data)
    months = sales_by_month(data)

    best_category = max(categories, key=categories.get)

    best_month = max(months, key=months.get)

    cities = sorted(set(row["city"] for row in data))

    city_comparison = compare_cities(
        data, cities[0], cities[1]
    )

    revenues, average_revenue = calculate_revenue(data)

    results = []

    results.append(f"Строк в файле: {len(data)}")
    results.append(f"Общая сумма продаж: {total_sales:.2f}")
    results.append(f"Средние продажи на строку: {average_sales:.2f}")

    results.append(
        f"Самая доходная категория: {best_category} "
        f"({categories[best_category]:.2f})"
    )

    results.append(
        f"Лучший месяц: {best_month} ({months[best_month]:.2f})"
    )

    results.append("Сравнение двух городов:")

    for city, value in city_comparison.items():
        results.append(f"{city}: {value:.2f}")

    results.append(
        f"Средняя выручка до скидки: {average_revenue:.2f}"
    )

    output = "\n".join(results)

    print(output)

    save_results(output)

    print("\nРезультаты записаны в results/answers.txt")


if __name__ == "__main__":
    main()
