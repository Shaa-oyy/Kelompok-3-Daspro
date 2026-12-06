#comit : Yossy Viranda Hastuti
#comit : Atikah Rahma Yoandra

import random

# =====================================
# PROJECT HEALTHY FOOD
# SISTEM REKOMENDASI MAKANAN BERGIZI
# SDGs 2 - ZERO HUNGER
# =====================================


# 1. DATA MENU MAKANAN
data_menu = {
    "Sarapan Pagi": [
        ["Oatmeal Pisang", "Oatmeal, pisang, dan susu", 330, 10,
         "Mengandung serat dan protein."],
        ["Roti dan Telur", "Roti gandum dan telur", 320, 16,
         "Memberikan energi dan protein."],
        ["Nasi Merah", "Nasi merah, telur, dan sayur", 380, 16,
         "Mengandung karbohidrat dan vitamin."]
    ],

    "Makan Siang": [
        ["Nasi Ayam", "Nasi, ayam, dan sayur", 520, 35,
         "Mengandung protein dan vitamin."],
        ["Nasi Pecel", "Nasi, sayur, dan tempe", 480, 18,
         "Mengandung serat dan protein nabati."],
        ["Ikan Bakar", "Nasi, ikan, dan sayur", 500, 32,
         "Mengandung protein dan omega-3."]
    ],

    "Makan Malam": [
        ["Sup Ayam", "Ayam, wortel, kentang, dan kol", 380, 24,
         "Mengandung protein dan serat."],
        ["Pepes Ikan", "Ikan, nasi, dan sayur", 450, 28,
         "Mengandung protein dan omega-3."],
        ["Tahu Tempe", "Tahu, tempe, dan bayam", 420, 19,
         "Mengandung protein nabati."]
    ],

    "Camilan Sehat": [
        ["Pisang", "Pisang segar", 105, 1,
         "Mengandung kalium dan energi."],
        ["Yoghurt Buah", "Yoghurt dan buah", 140, 6,
         "Mengandung kalsium dan vitamin."],
        ["Jagung Rebus", "Jagung manis", 120, 4,
         "Mengandung karbohidrat dan serat."]
    ],

    "Minuman Sehat": [
        ["Air Putih", "Air minum", 0, 0,
         "Membantu menjaga cairan tubuh."],
        ["Susu", "Susu sapi", 120, 8,
         "Mengandung protein dan kalsium."],
        ["Jus Jeruk", "Jeruk dan air tanpa gula", 90, 1,
         "Mengandung vitamin C."]
    ]
}


# 2. DATA REKOMENDASI BERDASARKAN USIA

menu_usia = {
    "Balita": {
        "Sarapan Pagi": "Bubur ayam dan pisang",
        "Makan Siang": "Nasi, ikan, dan sayur wortel",
        "Makan Malam": "Nasi, sup ayam, dan tahu",
        "Camilan Sehat": "Potongan buah dan yoghurt",
        "Minuman Sehat": "Air putih dan susu",
        "Manfaat": "Mendukung pertumbuhan dan perkembangan tubuh."
    },

    "Anak-anak": {
        "Sarapan Pagi": "Roti gandum dan telur",
        "Makan Siang": "Nasi, ayam, dan sayur bayam",
        "Makan Malam": "Nasi, ikan, dan sup sayuran",
        "Camilan Sehat": "Pisang dan jagung rebus",
        "Minuman Sehat": "Air putih dan susu",
        "Manfaat": "Mendukung pertumbuhan dan kesehatan tulang."
    },

    "Remaja": {
        "Sarapan Pagi": "Oatmeal, pisang, dan telur",
        "Makan Siang": "Nasi, ayam, tempe, dan sayur",
        "Makan Malam": "Nasi, ikan, dan tumis sayuran",
        "Camilan Sehat": "Yoghurt dan buah-buahan",
        "Minuman Sehat": "Air putih dan susu",
        "Manfaat": "Mendukung pertumbuhan dan aktivitas sehari-hari."
    },

    "Dewasa": {
        "Sarapan Pagi": "Roti gandum, telur, dan buah",
        "Makan Siang": "Nasi, ikan, tahu, dan sayuran",
        "Makan Malam": "Nasi merah, ayam, dan sup sayur",
        "Camilan Sehat": "Kacang-kacangan dan buah",
        "Minuman Sehat": "Air putih dan jus buah",
        "Manfaat": "Membantu menjaga energi dan kesehatan tubuh."
    },

    "Lansia": {
        "Sarapan Pagi": "Bubur kacang hijau dan telur",
        "Makan Siang": "Nasi, ikan, dan sayur bening",
        "Makan Malam": "Sup ayam dan nasi",
        "Camilan Sehat": "Pisang dan yoghurt",
        "Minuman Sehat": "Air putih dan susu",
        "Manfaat": "Mendukung kesehatan tulang, otot, dan pencernaan."
    }
}


# 3. INFORMASI GIZI

gizi = {
    "Karbohidrat": "Sumber energi tubuh.",
    "Protein": "Membantu pertumbuhan tubuh.",
    "Lemak": "Menyediakan energi.",
    "Serat": "Membantu pencernaan.",
    "Vitamin": "Menjaga kesehatan tubuh.",
    "Mineral": "Membantu fungsi tubuh.",
    "Air": "Menjaga keseimbangan cairan tubuh."
}


# 4. TIPS MAKAN SEHAT

tips = [
    "Biasakan sarapan setiap pagi.",
    "Konsumsi sayur dan buah.",
    "Makan makanan yang beragam.",
    "Konsumsi ikan, telur, dan tempe.",
    "Batasi gula, garam, dan lemak berlebihan.",
    "Minum air putih yang cukup.",
    "Jangan membuang makanan.",
    "Pastikan makanan bersih."
]


# 5. MENAMPILKAN JUDUL

def judul(teks):
    print("\n===================================")
    print(teks)
    print("===================================")


# 6. MENAMPILKAN DETAIL MAKANAN

def detail_menu(makanan):
    print("\nNama    :", makanan[0])
    print("Bahan   :", makanan[1])
    print("Kalori  :", makanan[2], "kkal")
    print("Protein :", makanan[3], "gram")
    print("Manfaat :", makanan[4])


# 7. REKOMENDASI MENU

def rekomendasi(kategori):
    judul(kategori.upper())

    daftar = data_menu[kategori]

    for i in range(len(daftar)):
        print(i + 1, ".", daftar[i][0])

    print("0. Kembali")

    pilih = input("\nPilih menu: ")

    if pilih.isdigit():
        nomor = int(pilih)

        if nomor >= 1 and nomor <= len(daftar):
            detail_menu(daftar[nomor - 1])
        elif nomor == 0:
            return
        else:
            print("Pilihan tidak tersedia.")
    else:
        print("Masukkan angka!")


# 8. REKOMENDASI MENU BERDASARKAN USIA

def rekomendasi_usia():
    judul("REKOMENDASI MENU BERDASARKAN USIA")

    usia = input("Masukkan usia Anda: ")

    if usia.isdigit():

        usia = int(usia)

        if usia >= 1 and usia <= 5:
            kelompok = "Balita"

        elif usia >= 6 and usia <= 9:
            kelompok = "Anak-anak"

        elif usia >= 10 and usia <= 18:
            kelompok = "Remaja"

        elif usia >= 19 and usia <= 59:
            kelompok = "Dewasa"

        elif usia >= 60:
            kelompok = "Lansia"

        else:
            print("Usia tidak tersedia.")
            return

        print("\nKelompok Usia:", kelompok)
        print("\nREKOMENDASI MAKANAN")

        for kategori in menu_usia[kelompok]:
            if kategori != "Manfaat":
                print(kategori, ":", menu_usia[kelompok][kategori])

        print("\nMANFAAT")
        print(menu_usia[kelompok]["Manfaat"])

    else:
        print("Masukkan usia menggunakan angka!")


# 9. INFORMASI KANDUNGAN GIZI

def informasi_gizi():
    judul("INFORMASI KANDUNGAN GIZI")

    for nama in gizi:
        print(nama, ":", gizi[nama])



# 10. PENCARIAN MENU

def cari_menu():
    judul("PENCARIAN MENU")

    cari = input("Masukkan nama makanan: ").lower()

    ditemukan = False

    for kategori in data_menu:
        for makanan in data_menu[kategori]:

            if cari in makanan[0].lower():
                detail_menu(makanan)
                ditemukan = True

    for kelompok in menu_usia:
        for kategori in menu_usia[kelompok]:

            if cari in menu_usia[kelompok][kategori].lower():
                print("\nKelompok Usia:", kelompok)
                print(kategori, ":", menu_usia[kelompok][kategori])
                ditemukan = True

    if ditemukan == False:
        print("Menu tidak ditemukan.")


# 11. REKOMENDASI MENU HARIAN

def menu_harian():
    judul("REKOMENDASI MENU HARIAN")

    total_kalori = 0
    total_protein = 0

    for kategori in data_menu:
        makanan = random.choice(data_menu[kategori])

        print("\n", kategori)
        detail_menu(makanan)

        total_kalori += makanan[2]
        total_protein += makanan[3]

    print("\nTOTAL KANDUNGAN GIZI")
    print("Kalori  :", total_kalori, "kkal")
    print("Protein :", total_protein, "gram")

    print("\nCatatan: Nilai gizi merupakan perkiraan.")


# 12. REKOMENDASI MENU MINGGUAN

def menu_mingguan():
    judul("REKOMENDASI MENU MINGGUAN")

    hari = ["Senin", "Selasa", "Rabu", "Kamis",
            "Jumat", "Sabtu", "Minggu"]

    for nama_hari in hari:
        print("\n==========", nama_hari, "==========")

        for kategori in data_menu:
            makanan = random.choice(data_menu[kategori])

            print(kategori, ":", makanan[0])


# 13. TIPS POLA MAKAN SEHAT

def tips_sehat():
    judul("TIPS POLA MAKAN SEHAT")

    for i in range(len(tips)):
        print(i + 1, ".", tips[i])


# 14. MANFAAT MAKANAN

def manfaat_menu():
    judul("MANFAAT SETIAP MENU")

    for kategori in data_menu:
        print("\n", kategori)

        for makanan in data_menu[kategori]:
            print(makanan[0], ":", makanan[4])


# 15. SIMPAN MENU KE FILE

def simpan_menu():
    file = open("menu_bergizi.txt", "w")

    file.write("REKOMENDASI MENU MAKANAN BERGIZI\n")

    for kategori in data_menu:
        file.write("\n" + kategori + "\n")

        for makanan in data_menu[kategori]:
            file.write("- " + makanan[0] + "\n")

    file.write("\nREKOMENDASI MENU BERDASARKAN USIA\n")

    for kelompok in menu_usia:
        file.write("\n" + kelompok + "\n")

        for kategori in menu_usia[kelompok]:
            file.write(kategori + ": " + menu_usia[kelompok][kategori] + "\n")

    file.close()

    print("Menu berhasil disimpan!")


# 16. TENTANG PROGRAM

def tentang():
    judul("TENTANG HEALTHY FOOD")

    print("HEALTHY FOOD adalah program rekomendasi")
    print("menu makanan bergizi.")

    print("\nTema: SDGs 2 - ZERO HUNGER")

    print("\nTujuan program:")
    print("1. Mengenalkan makanan bergizi.")
    print("2. Memberikan informasi kandungan gizi.")
    print("3. Merekomendasikan menu makanan.")
    print("4. Memberikan rekomendasi sesuai usia.")
    print("5. Mengajak masyarakat hidup sehat.")


# 17. MENU UTAMA

while True:

    judul("HEALTHY FOOD")

    print("SISTEM REKOMENDASI MENU MAKANAN BERGIZI")
    print("SDGs 2 - ZERO HUNGER")

    print("\n1. Sarapan Pagi")
    print("2. Makan Siang")
    print("3. Makan Malam")
    print("4. Camilan Sehat")
    print("5. Minuman Sehat")
    print("6. Rekomendasi Menu Berdasarkan Usia")
    print("7. Informasi Kandungan Gizi")
    print("8. Rekomendasi Menu Harian")
    print("9. Rekomendasi Menu Mingguan")
    print("10. Pencarian Menu")
    print("11. Tips Pola Makan Sehat")
    print("12. Manfaat Setiap Menu")
    print("13. Simpan Menu")
    print("14. Tentang Program")
    print("0. Keluar")

    pilihan = input("\nMasukkan pilihan: ")

    if pilihan == "1":
        rekomendasi("Sarapan Pagi")

    elif pilihan == "2":
        rekomendasi("Makan Siang")

    elif pilihan == "3":
        rekomendasi("Makan Malam")

    elif pilihan == "4":
        rekomendasi("Camilan Sehat")

    elif pilihan == "5":
        rekomendasi("Minuman Sehat")

    elif pilihan == "6":
        rekomendasi_usia()

    elif pilihan == "7":
        informasi_gizi()

    elif pilihan == "8":
        menu_harian()

    elif pilihan == "9":
        menu_mingguan()

    elif pilihan == "10":
        cari_menu()

    elif pilihan == "11":
        tips_sehat()

    elif pilihan == "12":
        manfaat_menu()

    elif pilihan == "13":
        simpan_menu()

    elif pilihan == "14":
        tentang()

    elif pilihan == "0":
        print("\nTerima kasih telah menggunakan HEALTHY FOOD!")
        break

    else:
        print("\nPilihan tidak tersedia!")
