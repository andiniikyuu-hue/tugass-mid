
# NIM: 22615040
# Nama: Andini
# Soal 5 - Arsip Peserta Praktikum

# Membuat daftar tiga peserta awal
peserta_awal = ["Ayu", "Budi", "Citra"]

# Menentukan peserta baru
peserta_baru = "Dinda"

# Menyimpan tiga nama awal ke file menggunakan mode w
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan satu nama baru menggunakan mode a
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca isi file menggunakan mode r
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

# Menampilkan hasil arsip peserta
print("===== ARSIP PESERTA PRAKTIKUM =====")
print(isi, end="")
print("===================================")
