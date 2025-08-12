# Fungsi untuk menghitung luas persegi panjang
def hitung_luas(panjang, lebar):
    return panjang * lebar

# Fungsi untuk menghitung keliling persegi panjang
def hitung_keliling(panjang, lebar):
    return 2 * (panjang + lebar)

# Program utama
print("Program Hitung Luas dan Keliling Persegi Panjang")

# Input dari pengguna
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))

# Memanggil fungsi dan menyimpan hasil
luas = hitung_luas(panjang, lebar)
keliling = hitung_keliling(panjang, lebar)

# Menampilkan hasil
print(f"Luas persegi panjang adalah: {luas}")
print(f"Keliling persegi panjang adalah: {keliling}")
