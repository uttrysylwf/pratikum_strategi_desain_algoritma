def solve_n_queens(n):
    """Mengembalikan (jumlah solusi, jumlah simpul yang dikunjungi)."""
    solutions = []
    board = [-1] * n          # board[row] = kolom ratu pada baris tsb
    nodes_visited = 0

    def is_safe(row, col):
        for prev_row in range(row):
            prev_col = board[prev_row]
            if prev_col == col or abs(prev_col - col) == abs(prev_row - row):
                return False
        return True

    def backtrack(row):
        nonlocal nodes_visited
        nodes_visited += 1
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1      # undo pilihan (backtrack)

    backtrack(0)
    return len(solutions), nodes_visited


def main():
    print("=== MODUL 4: BACKTRACKING (N-QUEENS) ===")

    print("\n--- Pengujian dasar ---")
    for n_val in [4, 6, 8]:
        total_sol, simpul = solve_n_queens(n_val)
        print(f"N = {n_val} | Solusi Valid: {total_sol} | Simpul Dikunjungi: {simpul}")

    print("\n--- Tabel Perbandingan dengan Brute Force (N^N) ---")
    print(f"{'N':>3} | {'Solusi':>6} | {'Simpul BT':>10} | "
          f"{'Brute Force (N^N)':>18} | {'Efisiensi Pruning':>18}")
    for n_val in [4, 6, 8]:
        total_sol, simpul = solve_n_queens(n_val)
        brute = n_val ** n_val
        efisiensi = (1 - simpul / brute) * 100      # persen ruang yang dipangkas
        rasio = brute / simpul                      # berapa kali lebih sedikit
        print(f"{n_val:>3} | {total_sol:>6} | {simpul:>10} | "
              f"{brute:>18,} | {efisiensi:>8.2f}% ({rasio:,.0f}x)")


if __name__ == "__main__":
    main()
