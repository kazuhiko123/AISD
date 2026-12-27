from concurrent.futures import ThreadPoolExecutor
from statistics import median
from time import perf_counter
import numpy as np


def multiply(a, b):
    return np.einsum("ik,kj->ij", a, b, optimize=False)


def parallel(a, b, workers):
    parts = np.array_split(a, workers, axis=0)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(lambda part: multiply(part, b), parts))

    return np.vstack(rows)


def benchmark(a, b, workers, expected):
    times = []

    for _ in range(5):
        start = perf_counter()

        if workers == 0:
            result = multiply(a, b)
        else:
            result = parallel(a, b, workers)

        times.append((perf_counter() - start) * 1000)

        if not np.array_equal(result, expected):
            raise ValueError(f"Ошибка умножения при workers={workers}")

    name = "Последовательно" if workers == 0 else f"Потоков {workers}"

    print(f"{name:<18} {median(times):.3f} мс")


if __name__ == "__main__":
    rng = np.random.default_rng(42)

    for n in (100, 300, 500):
        a = rng.integers(0, 10, size=(n, n), dtype=np.int64)
        b = rng.integers(0, 10, size=(n, n), dtype=np.int64)

        expected = a @ b

        print(f"\nМатрицы {n} × {n}")

        for workers in (0, 1, 2, 4, 8):
            benchmark(a, b, workers, expected)

        print("Все результаты совпадают.")