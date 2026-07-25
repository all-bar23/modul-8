print("--- Program Hitung Luas Persegi (Modifikasi) ---")
try:
    sisi = float(input("Masukkan panjang sisi positif (angka): "))
    
    # Melempar eksepsi secara manual sebagai konsekuensi dari masukan yang salah
    if sisi < 0:
        raise ValueError("Panjang sisi tidak boleh bernilai negatif!")
        
    luas = sisi * sisi
    print(f"Luas persegi adalah: {luas}")

except ValueError as e:
    # Menangkap ValueError yang dilempar oleh raise atau akibat salah tipe data
    print(f"Terjadi kesalahan input: {e}")
except KeyboardInterrupt:
    # Menangkap eksepsi saat user menekan Ctrl+C
    print("\nProgram dibatalkan oleh pengguna (Ctrl+C).")