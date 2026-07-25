print("--- Program Hitung Luas Persegi ---")
try:
    sisi = float(input("Masukkan panjang sisi (angka): "))
    luas = sisi * sisi
    print(f"Luas persegi adalah: {luas}")
except ValueError:
    # Menangkap ValueError yang muncul saat fungsi menerima argumen dengan tipe data yang salah
    print("Kesalahan: Anda harus memasukkan tipe data numerik!")