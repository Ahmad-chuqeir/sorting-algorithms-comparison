import csv
from random import Random
from statistics import median
from time import perf_counter
from heapsort import heapsort
from powersort import powersort


def make_input(n, kind, rng):
    a = [rng.randrange(n) for _ in range(n)]
    if kind != 'random':
        a.sort()
    if kind == 'partially sorted':
        for _ in range(max(1, n // 100)):
            i, j = rng.randrange(n), rng.randrange(n)
            a[i], a[j] = a[j], a[i]
    return a


def main():
    rng = Random(42)
    with open('results.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['input', 'n', 'algorithm', 'median_ms'])
        for kind in ('random', 'sorted', 'partially sorted'):
            for n in (1000, 10000, 100000):
                times = {'HeapSort': [], 'PowerSort': []}
                for rep in range(5):
                    original = make_input(n, kind, rng)
                    expected = sorted(original)
                    methods = [('HeapSort', heapsort), ('PowerSort', powersort)]
                    if rep % 2:
                        methods.reverse()
                    for name, method in methods:
                        a = original.copy()
                        t = perf_counter()
                        method(a)
                        times[name].append((perf_counter() - t) * 1000)
                        assert a == expected, name
                for name, samples in times.items():
                    writer.writerow([kind, n, name, round(median(samples), 3)])
                    print(kind, n, name, round(median(samples), 3), 'ms')


if __name__ == '__main__':
    main()
