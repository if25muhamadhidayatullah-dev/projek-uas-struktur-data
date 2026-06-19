import csv
from collections import deque

FILE_CSV = "buku.csv"

# Queue untuk antrean peminjaman
antrian_peminjaman = deque()


# Membaca data dari CSV ke Hash Map (Dictionary)
def load_buku():
    data = {}

    try:
        with open(FILE_CSV, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                data[row["ID"]] = {
                    "judul": row["Judul"],
                    "penulis": row["Penulis"],
                    "tahun": row["Tahun"],
                    "stok": int(row["Stok"])
                }

    except FileNotFoundError:
        pass

    return data


# Menyimpan data ke CSV
def simpan_buku(data):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["ID", "Judul", "Penulis", "Tahun", "Stok"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for id_buku, buku in data.items():
            writer.writerow({
                "ID": id_buku,
                "Judul": buku["judul"],
                "Penulis": buku["penulis"],
                "Tahun": buku["tahun"],
                "Stok": buku["stok"]
            })


# CREATE
def tambah_buku(data):
    id_buku = input("Masukkan ID Buku : ")

    if id_buku in data:
        print("ID sudah ada!")
        return

    judul = input("Judul : ")
    penulis = input("Penulis : ")
    tahun = input("Tahun : ")
    stok = int(input("Stok : "))

    data[id_buku] = {
        "judul": judul,
        "penulis": penulis,
        "tahun": tahun,
        "stok": stok
    }

    simpan_buku(data)
    print("Data berhasil ditambahkan.")


# READ
def tampilkan_buku(data):
    if not data:
        print("Data kosong.")
        return

    print("\n=== DAFTAR BUKU ===")

    for id_buku, buku in data.items():
        print(f"""
ID      : {id_buku}
Judul   : {buku['judul']}
Penulis : {buku['penulis']}
Tahun   : {buku['tahun']}
Stok    : {buku['stok']}
--------------------------
""")


# SEARCHING
def cari_buku(data):
    keyword = input("Masukkan Judul Buku : ").lower()

    ditemukan = False

    for id_buku, buku in data.items():
        if keyword in buku["judul"].lower():
            print("\nBuku ditemukan")
            print("ID :", id_buku)
            print("Judul :", buku["judul"])
            print("Penulis :", buku["penulis"])
            print("Tahun :", buku["tahun"])
            print("Stok :", buku["stok"])
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan.")


# UPDATE
def update_buku(data):
    id_buku = input("Masukkan ID Buku : ")

    if id_buku not in data:
        print("Data tidak ditemukan.")
        return

    data[id_buku]["judul"] = input("Judul Baru : ")
    data[id_buku]["penulis"] = input("Penulis Baru : ")
    data[id_buku]["tahun"] = input("Tahun Baru : ")
    data[id_buku]["stok"] = int(input("Stok Baru : "))

    simpan_buku(data)
    print("Data berhasil diperbarui.")


# DELETE
def hapus_buku(data):
    id_buku = input("Masukkan ID Buku : ")

    if id_buku in data:
        del data[id_buku]
        simpan_buku(data)
        print("Data berhasil dihapus.")
    else:
        print("Data tidak ditemukan.")


# SORTING
def sort_buku(data):
    pilihan = input(
        "\nUrutkan berdasarkan:\n"
        "1. Judul\n"
        "2. Tahun\n"
        "Pilih : "
    )

    if pilihan == "1":
        hasil = sorted(data.items(),
                        key=lambda x: x[1]["judul"])

    elif pilihan == "2":
        hasil = sorted(data.items(),
                        key=lambda x: x[1]["tahun"])

    else:
        print("Pilihan tidak valid.")
        return

    print("\n=== HASIL SORTING ===")

    for id_buku, buku in hasil:
        print(id_buku, "-", buku["judul"])


# QUEUE
def pinjam_buku(data):
    nama = input("Nama Peminjam : ")
    judul = input("Judul Buku : ")

    antrian_peminjaman.append((nama, judul))

    print("Masuk antrean peminjaman.")


def proses_peminjaman():
    if not antrian_peminjaman:
        print("Tidak ada antrean.")
        return

    peminjam = antrian_peminjaman.popleft()

    print("\nPeminjaman Diproses")
    print("Nama :", peminjam[0])
    print("Buku :", peminjam[1])


# MENU
def menu():
    data = load_buku()

    while True:
        print("""
===== SISTEM MANAJEMEN PERPUSTAKAAN =====

1. Tambah Buku
2. Tampilkan Buku
3. Cari Buku
4. Update Buku
5. Hapus Buku
6. Sorting Buku
7. Tambah Antrean Peminjaman
8. Proses Peminjaman
9. Keluar
""")

        pilih = input("Pilih Menu : ")

        match pilih:
            case "1":
                tambah_buku(data)

            case "2":
                tampilkan_buku(data)

            case "3":
                cari_buku(data)

            case "4":
                update_buku(data)

            case "5":
                hapus_buku(data)

            case "6":
                sort_buku(data)

            case "7":
                pinjam_buku(data)

            case "8":
                proses_peminjaman()

            case "9":
                print("Program selesai.")
                break

            case _:
                print("Menu tidak tersedia.")


menu()