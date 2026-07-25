# Dictionary data nilai mahasiswa
data_nilai = {
    "A01": 85,
    "A02": 90,
    "A03": 78
}

print("--- Program Pencarian Nilai ---")
try:
    nim = input("Masukkan NIM Mahasiswa (contoh: A01): ")
    # Berpotensi memicu KeyError jika NIM tidak ada di dictionary
    nilai = data_nilai[nim]
    print(f"Nilai mahasiswa dengan NIM {nim} adalah {nilai}")
    
except KeyError:
    # Menangkap KeyError
    print(f"Kesalahan: Data dengan NIM '{nim}' tidak ditemukan di dalam sistem.")
    
finally:
    # Blok ini menjamin pengeksekusian perintah tidak tergantung oleh terjadi tidaknya eksepsi
    print("Proses pencarian nilai telah selesai dieksekusi.")A01