import random
import time
import math


def merge(left, right):
    result = []
    i = j = comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result, comparisons


def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:], 0

    mid = len(arr) // 2
    left, comp_left = merge_sort(arr[:mid])
    right, comp_right = merge_sort(arr[mid:])
    merged, comp_merge = merge(left, right)
    return merged, comp_left + comp_right + comp_merge


def merge_count_inversions(arr):
    if len(arr) <= 1:
        return arr[:], 0

    mid = len(arr) // 2
    left, inv_left = merge_count_inversions(arr[:mid])
    right, inv_right = merge_count_inversions(arr[mid:])

    merged = []
    i = j = 0
    inversions = inv_left + inv_right

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            inversions += len(left) - i
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, inversions

# Cara lambat O(n^2) untuk mengecek hasil (pembanding saja)
def inversi_brute_force(arr):
    total = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                total += 1
    return total

def main():
    print("=== MODUL 1: DIVIDE AND CONQUER ===")
    data = [38, 27, 43, 3, 9, 82, 10]
    hasil, jumlah = merge_sort(data)
    print("Data awal:", data)
    print("Hasil Merge Sort:", hasil)
    print("Jumlah perbandingan:", jumlah)

    contoh = [2, 4, 1, 3, 5]
    terurut, inversi = merge_count_inversions(contoh)
    print("\nContoh Inversion Count:", contoh)
    print("Data terurut:", terurut)
    print("Jumlah inversi:", inversi)

    print("\n=== EKSPERIMEN UKURAN DATA ===")
    rng = random.Random(42)
    for n in (100, 1000, 10000):
        data_uji = [rng.randint(0, 100000) for _ in range(n)]
        mulai = time.perf_counter()
        hasil, perbandingan = merge_sort(data_uji)
        waktu_ms = (time.perf_counter() - mulai) * 1000
        rasio = perbandingan / (n * math.log2(n))
        print(f"n={n:>5} | perbandingan={perbandingan:>7} | "
              f"waktu={waktu_ms:.3f} ms | rasio={rasio:.4f}")

    print("\n=== VERIFIKASI INVERSI ===")
    rng2 = random.Random(7)
    for _ in range(100):
        a = [rng2.randint(0, 50) for _ in range(rng2.randint(0, 30))]
        assert merge_count_inversions(a)[1] == inversi_brute_force(a)
    print("Semua 100 uji acak lolos")

if __name__ == "__main__":
    main()
