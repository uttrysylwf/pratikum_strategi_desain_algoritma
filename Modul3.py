import random
import sys
import time

sys.setrecursionlimit(10000)


# ---------------------------------------------------------------
# 1. Rekursif Naif (tanpa cache) + penghitung pemanggilan
# ---------------------------------------------------------------
def knapsack_naif(weights, values, capacity):
    n = len(weights)
    calls = 0

    def dp(i, rem_cap):
        nonlocal calls
        calls += 1
        if i == n or rem_cap == 0:
            return 0
        if weights[i] > rem_cap:
            return dp(i + 1, rem_cap)
        ambil = values[i] + dp(i + 1, rem_cap - weights[i])
        lewat = dp(i + 1, rem_cap)
        return max(ambil, lewat)

    return dp(0, capacity), calls


# ---------------------------------------------------------------
# 2. Memoization (Top-Down)
# ---------------------------------------------------------------
def knapsack_memo(weights, values, capacity):
    n = len(weights)
    memo = {}

    def dp(i, rem_cap):
        if i == n or rem_cap == 0:
            return 0
        if (i, rem_cap) in memo:
            return memo[(i, rem_cap)]
        if weights[i] > rem_cap:
            res = dp(i + 1, rem_cap)
        else:
            ambil = values[i] + dp(i + 1, rem_cap - weights[i])
            lewat = dp(i + 1, rem_cap)
            res = max(ambil, lewat)
        memo[(i, rem_cap)] = res
        return res

    return dp(0, capacity), len(memo)


# ---------------------------------------------------------------
# 3. Tabulation (Bottom-Up), tabel 2D: O(n x W) memori
# ---------------------------------------------------------------
def knapsack_tab(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w],
                )
            else:
                dp[i][w] = dp[i - 1][w]
    return dp[n][capacity]


# ---------------------------------------------------------------
# TUGAS MODIFIKASI 3: Tabulation 1D, O(W) memori
# Kapasitas HARUS diiterasi dari besar ke kecil supaya setiap
# barang hanya dipakai satu kali (sifat 0/1).
# ---------------------------------------------------------------
def knapsack_tab_1d(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for i in range(len(weights)):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], values[i] + dp[w - weights[i]])
    return dp[capacity]


# ---------------------------------------------------------------
# Pengukuran waktu
# ---------------------------------------------------------------
def ukur(fungsi, *args):
    mulai = time.perf_counter()
    hasil = fungsi(*args)
    waktu_ms = (time.perf_counter() - mulai) * 1000
    return hasil, waktu_ms


def main():
    print("=== MODUL 3: DYNAMIC PROGRAMMING ===")

    # Pengujian dasar dari modul
    w_list = [10, 20, 30]
    v_list = [60, 100, 120]
    maks_memo, jumlah_state = knapsack_memo(w_list, v_list, 50)
    maks_tab = knapsack_tab(w_list, v_list, 50)
    maks_1d = knapsack_tab_1d(w_list, v_list, 50)
    print(f"Memoization: {maks_memo} (States: {jumlah_state}) | "
          f"Tabulation: {maks_tab} | Tabulation 1D: {maks_1d}")

    # Tugas Eksperimen 3: n = 25, W = 500
    print("\n=== EKSPERIMEN n = 25, W = 500 ===")
    rng = random.Random(42)
    n, W = 25, 500
    berat = [rng.randint(10, 100) for _ in range(n)]
    nilai = [rng.randint(10, 200) for _ in range(n)]
    print("Berat:", berat)
    print("Nilai:", nilai)

    (opt_naif, calls), t_naif = ukur(knapsack_naif, berat, nilai, W)
    (opt_memo, states), t_memo = ukur(knapsack_memo, berat, nilai, W)
    opt_tab, t_tab = ukur(knapsack_tab, berat, nilai, W)
    opt_1d, t_1d = ukur(knapsack_tab_1d, berat, nilai, W)

    print(f"\n{'Metode':<28}{'Optimal':>8}{'State/Sel':>13}{'Waktu (ms)':>13}")
    print(f"{'Rekursif Naif':<28}{opt_naif:>8}{calls:>13}{t_naif:>13.3f}")
    print(f"{'Memoization':<28}{opt_memo:>8}{states:>13}{t_memo:>13.3f}")
    print(f"{'Tabulation (2D)':<28}{opt_tab:>8}{n * W:>13}{t_tab:>13.3f}")
    print(f"{'Tabulation 1D (O(W))':<28}{opt_1d:>8}{W + 1:>13}{t_1d:>13.3f}")

    # Verifikasi: keempat metode harus sama
    assert opt_naif == opt_memo == opt_tab == opt_1d
    print("\nSemua metode menghasilkan nilai optimal yang sama.")

    # Verifikasi acak: 1D harus sama dengan 2D
    rng2 = random.Random(7)
    for _ in range(200):
        m = rng2.randint(0, 12)
        w = [rng2.randint(1, 15) for _ in range(m)]
        v = [rng2.randint(1, 50) for _ in range(m)]
        cap = rng2.randint(0, 40)
        assert knapsack_tab(w, v, cap) == knapsack_tab_1d(w, v, cap)
    print("Verifikasi 1D vs 2D: 200 uji acak lolos.")


if __name__ == "__main__":
    main()
