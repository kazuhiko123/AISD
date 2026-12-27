from concurrent.futures import ThreadPoolExecutor
from statistics import median
from time import perf_counter
import numpy as np

L, R = -100, 100


def stats(a):
    return (
        int(a.sum(dtype=np.int64)),
        int(a.min()),
        int(a.max()),
        int(np.count_nonzero((a >= L) & (a <= R)))
    )


def parallel(a, workers):
    parts = np.array_split(a, workers)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(stats, parts))

    sums, mins, maxs, counts = zip(*results)

    return sum(sums), min(mins), max(maxs), sum(counts)


def benchmark(a, workers, expected):
    times = []

    for _ in range(5):
        start = perf_counter()

        result = stats(a) if workers == 0 else parallel(a, workers)

        times.append((perf_counter() - start) * 1000)

        if result != expected:
            raise ValueError(f"Результаты расходятся при workers={workers}")

    name = "Последовательно" if workers == 0 else f"Потоков {workers}"

    print(f"{name:<18} {median(times):.3f} мс")


if __name__ == "__main__":
    rng = np.random.default_rng(42)

    a = rng.integers(
        -1000, 1001,
        size=5_000_000,
        dtype=np.int32
    )

    expected = stats(a)

    print("Сумма", expected[0])
    print("Минимум", expected[1])
    print("Максимум", expected[2])
    print(f"Количество в [{L}, {R}]", expected[3])

    for workers in (0, 1, 2, 4, 8):
        benchmark(a, workers, expected)

    print("Все результаты совпадают.")