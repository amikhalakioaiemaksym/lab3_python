"""
Лабораторна робота №3. Варіант 6.
"""

import random


# ---------------------------------------------------------------------------
# Завдання 1. Вектор B(i) – кількість різних елементів i-го рядка матриці A
# ---------------------------------------------------------------------------
def count_distinct(vector):
    """Функція: кількість різних елементів вектора."""
    distinct = []
    for x in vector:
        if x not in distinct:
            distinct.append(x)
    return len(distinct)


def build_vector(matrix, b):
    """
    Процедура: заповнює вектор b так, що b[i] дорівнює кількості
    різних елементів i-го рядка матриці (використовує count_distinct).
    """
    b.clear()
    for row in matrix:
        b.append(count_distinct(row))


def print_vector(vector, per_row=10):
    """Друкує вектор по per_row елементів у рядку."""
    for start in range(0, len(vector), per_row):
        print(*(f"{x:4d}" for x in vector[start:start + per_row]), sep="")


def read_matrix(n):
    print(f"Введіть {n} рядків по {n} цілих чисел (через пробіл):")
    matrix = []
    for i in range(n):
        while True:
            row = list(map(int, input(f"Рядок {i + 1}: ").split()))
            if len(row) == n:
                break
            print(f"Потрібно рівно {n} чисел, спробуйте ще раз.")
        matrix.append(row)
    return matrix


def task1():
    while True:
        n = int(input("Розмір матриці n (1..20): "))
        if 1 <= n <= 20:
            break
        print("n має бути від 1 до 20.")

    mode = input("1 - ввести матрицю вручну, 2 - згенерувати випадково: ").strip()
    if mode == "1":
        a = read_matrix(n)
    else:
        a = [[random.randint(1, max(2, n // 2)) for _ in range(n)]
             for _ in range(n)]

    print("\nМатриця A:")
    for row in a:
        print(*(f"{x:4d}" for x in row), sep="")

    b = []
    build_vector(a, b)
    print("\nВектор B (кількість різних елементів у рядках):")
    print_vector(b, 10)


# ---------------------------------------------------------------------------
# Завдання 2. Середній зріст чоловіків серед n = 20 осіб
# ---------------------------------------------------------------------------
PERSONS = 20
MALE_MARKS = ("ч", "м", "m")        # ч - чоловік (також м / m)
FEMALE_MARKS = ("ж", "f")           # ж - жінка (також f)


def average_male_height(heights, sexes):
    """Середній зріст чоловіків; None, якщо чоловіків немає."""
    total = 0
    count = 0
    for h, s in zip(heights, sexes):
        if s in MALE_MARKS:
            total += h
            count += 1
    return total / count if count else None


def task2():
    heights = []
    sexes = []
    print(f"Введіть для кожної з {PERSONS} осіб зріст (см) і стать "
          "(ч - чоловік, ж - жінка) через пробіл, наприклад: 180 ч")
    for i in range(1, PERSONS + 1):
        while True:
            parts = input(f"Особа {i}: ").split()
            if len(parts) == 2 and parts[1].lower() in MALE_MARKS + FEMALE_MARKS:
                try:
                    heights.append(float(parts[0].replace(",", ".")))
                    sexes.append(parts[1].lower())
                    break
                except ValueError:
                    pass
            print("Невірний формат, спробуйте ще раз (наприклад: 180 ч).")

    avg = average_male_height(heights, sexes)
    if avg is None:
        print("Серед введених осіб чоловіків немає.")
    else:
        print(f"Середній зріст чоловіків: {avg:.2f} см")


# ---------------------------------------------------------------------------
# Завдання 3. Страйки політичних партій
# ---------------------------------------------------------------------------
def is_weekend(day):
    """День 1 – понеділок, тому дні 6 і 7 кожного тижня – вихідні."""
    return day % 7 in (6, 0)


def count_strikes(n, schedules):
    """
    n - кількість днів у році, schedules - список пар (a_i, b_i).
    Повертає кількість днів, у які є страйк (хоча б однієї партії)
    і які не є вихідними.
    """
    strike = bytearray(n + 1)               # strike[d] = 1, якщо в день d є страйк
    for a, b in schedules:
        for day in range(a, n + 1, b):
            strike[day] = 1
    return sum(1 for day in range(1, n + 1)
               if strike[day] and not is_weekend(day))


def task3():
    n, k = map(int, input("Введіть N і K: ").split())
    schedules = []
    for i in range(k):
        a, b = map(int, input(f"a{i + 1} b{i + 1}: ").split())
        schedules.append((a, b))
    print(count_strikes(n, schedules))


# ---------------------------------------------------------------------------
def main():
    tasks = {"1": task1, "2": task2, "3": task3}
    while True:
        print("\nОберіть завдання (1-3), 0 - вихід")
        choice = input("> ").strip()
        if choice == "0":
            break
        if choice in tasks:
            tasks[choice]()
        else:
            print("Невірний вибір")


if __name__ == "__main__":
    main()
