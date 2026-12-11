# ---------------------------------------------------------------
# Interval Scheduling
# ---------------------------------------------------------------
def bentrok(a, b):
    """Dua aktivitas bentrok jika waktunya saling tumpang tindih."""
    return a[0] < b[1] and b[0] < a[1]


def interval_scheduling(intervals, criterion="finish"):
    """
    Memilih aktivitas yang tidak saling bertumpang tindih.
    criterion: "finish"   -> waktu selesai paling awal (optimal)
               "start"    -> waktu mulai paling awal
               "duration" -> durasi terpendek
    Pengecekan bentrok dilakukan ke SEMUA aktivitas yang sudah dipilih,
    sehingga benar untuk ketiga kriteria.
    """
    if criterion == "finish":
        ordered = sorted(intervals, key=lambda x: (x[1], x[0]))
    elif criterion == "start":
        ordered = sorted(intervals, key=lambda x: (x[0], x[1]))
    elif criterion == "duration":
        ordered = sorted(intervals, key=lambda x: (x[1] - x[0], x[0]))
    else:
        raise ValueError("Kriteria harus finish, start, atau duration.")

    selected = []
    for akt in ordered:
        if all(not bentrok(akt, t) for t in selected):
            selected.append(akt)
    return sorted(selected)


# ---------------------------------------------------------------
# Fractional Knapsack
# ---------------------------------------------------------------
def fractional_knapsack(items, capacity):
    """
    items: daftar tuple (nama, nilai, berat). Barang boleh diambil sebagian.
    Mengembalikan (nilai total, rencana pengambilan).
    """
    ordered = sorted(items, key=lambda x: x[1] / x[2], reverse=True)
    total_value = 0.0
    plan = []
    remaining = capacity

    for name, value, weight in ordered:
        if remaining <= 0:
            break
        if weight <= remaining:
            total_value += value
            remaining -= weight
            plan.append((name, 1.0))
        else:
            fraction = remaining / weight
            total_value += value * fraction
            plan.append((name, round(fraction, 2)))
            remaining = 0

    return total_value, plan


# ---------------------------------------------------------------
# Tampilan hasil
# ---------------------------------------------------------------
KRITERIA = [
    ("finish", "Selesai terawal (optimal)"),
    ("start", "Mulai terawal"),
    ("duration", "Durasi terpendek"),
]


def tampilkan(judul, data):
    print(judul, data)
    for kode, nama in KRITERIA:
        hasil = interval_scheduling(data, kode)
        print(f"   {nama:<26}: {len(hasil)} aktivitas {hasil}")


def main():
    print("=== MODUL 2: GREEDY ===")

    aktivitas = [
        (1, 4), (3, 5), (0, 6), (5, 7),
        (3, 9), (5, 9), (6, 10), (8, 11),
    ]
    print("\nJadwal Terpilih (selesai terawal):",
          interval_scheduling(aktivitas, "finish"))

    barang = [("Emas", 60, 10), ("Perak", 100, 20), ("Perunggu", 120, 30)]
    nilai_maks, komposisi = fractional_knapsack(barang, 50)
    print("Nilai Maksimum:", nilai_maks, "| Komposisi:", komposisi)

    print("\n--- Tabel perbandingan kriteria (data modul) ---")
    tampilkan("Data modul:", aktivitas)

    print("\n--- Contoh kasus penyangkal (counterexample) ---")
    tampilkan("Mulai terawal gagal:", [(1, 10), (2, 3), (4, 5), (6, 7)])
    tampilkan("Durasi terpendek gagal:", [(0, 5), (4, 7), (6, 10)])
    tampilkan("Keduanya gagal:", [(2, 8), (3, 7), (6, 8), (7, 11)])


if __name__ == "__main__":
    main()
