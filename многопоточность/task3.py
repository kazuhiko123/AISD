from concurrent.futures import ThreadPoolExecutor
from math import isqrt
from statistics import median
from time import perf_counter
import numpy as np


def sieve(n):
    flags = np.ones(n + 1, dtype=bool)

    flags[:2] = False

    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p::p] = False

    return flags


def parallel(n, workers):
    if n < 2:
        return 0

    primes = np.flatnonzero(sieve(isqrt(n))).tolist()

    def segment(i):
        left = 2 + (n - 1) * i // workers
        right = 2 + (n - 1) * (i + 1) // workers

        flags = np.ones(right - left, dtype=bool)

        for p in primes:
            if p * p >= right:
                break

            first = max(
                p * p,
                (left + p - 1) // p * p
            )

            flags[first - left::p] = False

        return int(np.count_nonzero(flags))

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return sum(pool.map(segment, range(workers)))


def benchmark(n, workers, expected):
    times = []

    for _ in range(5):
        start = perf_counter()

        if workers == 0:
            result = int(np.count_nonzero(sieve(n)))
        else:
            result = parallel(n, workers)

        times.append((perf_counter() - start) * 1000)

        if result != expected:
            raise ValueError(f"Ошибка подсчёта при workers={workers}")

    name = "Последовательно" if workers == 0 else f"Потоков {workers}"

    print(f"{name:<18} {median(times):.3f} мс")


if __name__ == "__main__":
    for n in (1_000_000, 5_000_000, 10_000_000):

        expected = int(np.count_nonzero(sieve(n)))

        print(f"\nN = {n}")
        print("Количество простых чисел", expected)

        for workers in (0, 1, 2, 4, 8):
            benchmark(n, workers, expected)

        print("Все результаты совпадают.")