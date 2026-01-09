import time
import matplotlib.pyplot as plt
import sys

sys.setrecursionlimit(2000)

#Algoritma Rekursif
def tribonacci_recursive(n):
    if n == 0 or n == 1:
        return 0
    if n == 2:
        return 1
    return tribonacci_recursive(n-1) + tribonacci_recursive(n-2) + tribonacci_recursive(n-3)

#Algoritma Iteratif
def tribonacci_iterative(n):
    if n == 0 or n == 1:
        return 0
    if n == 2:
        return 1
    
    a, b, c = 0, 0, 1
    
    for _ in range(3, n + 1):
        next_val = a + b + c
        a = b
        b = c
        c = next_val
        
    return c

#Pengujian
def run_benchmark():
    print("="*60)
    print(f"{'N':<5} | {'Waktu Rekursif (detik)':<25} | {'Waktu Iteratif (detik)':<25}")
    print("="*60)

    test_values = list(range(1, 33)) 
    
    times_rec = []
    times_iter = []

    for n in test_values:
        # --- Ukur Rekursif ---
        start_time = time.time()
        tribonacci_recursive(n)
        end_time = time.time()
        rec_duration = end_time - start_time
        times_rec.append(rec_duration)

        # --- Ukur Iteratif ---
        start_time = time.time()
        tribonacci_iterative(n)
        end_time = time.time()
        iter_duration = end_time - start_time
        times_iter.append(iter_duration)

        print(f"{n:<5} | {rec_duration:.8f} s              | {iter_duration:.8f} s")

    print("="*60)
    print("Pengujian selesai. Menyiapkan grafik...")
    return test_values, times_rec, times_iter

#Grafik Visualisasi
def plot_results(n_vals, t_rec, t_iter):
    plt.figure(figsize=(10, 6))
    
    # Plot Garis Rekursif (Merah)
    plt.plot(n_vals, t_rec, label='Rekursif (Naif) - O(3^n)', color='red', marker='o', linestyle='-')
    
    # Plot Garis Iteratif (Biru)
    plt.plot(n_vals, t_iter, label='Iteratif - O(n)', color='blue', marker='x', linestyle='--')
    
    plt.title('Perbandingan Running Time: Tribonacci Rekursif vs Iteratif', fontsize=14)
    plt.xlabel('Nilai Input (N)', fontsize=12)
    plt.ylabel('Waktu Eksekusi (detik)', fontsize=12)
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.legend()
    
    filename = 'grafik_perbandingan_tribonacci.png'
    plt.savefig(filename)
    print(f"Grafik berhasil disimpan sebagai '{filename}'")
    
    plt.show()

if __name__ == "__main__":
    n_data, t_rec, t_iter = run_benchmark()
    plot_results(n_data, t_rec, t_iter)