SIZE = 10
hashTable = [None] * SIZE
products = []

def hashFunction(key):
    return key % SIZE

def insertProduct(kode, nama, harga):
    index = hashFunction(kode)

    while hashTable[index] is not None:
        index = (index + 1) % SIZE

    data = {
        "kode": kode,
        "nama": nama,
        "harga": harga
    }

    hashTable[index] = data  
    products.append(data)  

def tampilData():  
    print("\nDaftar Produk")

    for data in products:
        print(data["kode"], "-", data["nama"], "-", data["harga"])

def cariProduk(kode):  
    index = hashFunction(kode)  

    start = index  

    while hashTable[index] is not None:
        if hashTable[index]["kode"] == kode:
            print("\nData Ditemukan")
            print("Kode :", hashTable[index]["kode"])
            print("Nama :", hashTable[index]["nama"])
            print("Harga :", hashTable[index]["harga"])
            return

        index = (index + 1) % SIZE

        if index == start:
            break

    print("\nData tidak ditemukan.")


def selectionSort():
    data = products.copy()

    n = len(data)

    for i in range(n - 1):
        minimum = i

        for j in range(i + 1, n):
            if data[j]["harga"] < data[minimum]["harga"]:
                minimum = j

        data[i], data[minimum] = data[minimum], data[i]

    print("\nHasil Pengurutan Harga Ascending")

    for item in data:
        print(item["kode"], "-", item["nama"], "-", item["harga"])


insertProduct(101, "Mouse", 120000)
insertProduct(205, "Keyboard", 250000)
insertProduct(118, "Flashdisk", 85000)
insertProduct(310, "Monitor", 1750000)
insertProduct(412, "Printer", 950000)
insertProduct(523, "TWS", 450000)
insertProduct(634, "Webcam", 375000)


while True:
    print("\n===== MENU =====")
    print("1. Tampilkan Data")
    print("2. Cari Produk")
    print("3. Urutkan Harga")
    print("4. Keluar")

    pilih = input("Pilih menu : ")

    if pilih == "1":
        tampilData()

    elif pilih == "2":
        kode = int(input("Masukkan kode produk : "))
        cariProduk(kode)

    elif pilih == "3":
        selectionSort()

    elif pilih == "4":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia.")

# output :
# ===== MENU =====
# 1. Tampilkan Data
# 2. Cari Produk
# 3. Urutkan Harga
# 4. Keluar

# pilih menu : 1

# Daftar Produk
# 101 - Mouse - 120000
# 205 - Keyboard - 250000
# 118 - Flashdisk - 85000
# 310 - Monitor - 1750000
# 412 - Printer - 950000
# 523 - TWS - 450000
# 634 - Webcam - 375000

# pilih menu : 2
# Masukkan kode produk : 310
# Data Ditemukan
# Kode : 310
# Nama : Monitor
# Harga : 1750000

# pilih menu : 2
# Masukkan kode produk : 999
# Data tidak ditemukan.

# pilih menu : 3
# Hasil Pengurutan Harga Ascending
# 118 - Flashdisk - 85000
# 101 - Mouse - 120000
# 205 - Keyboard - 250000
# 634 - Webcam - 375000
# 523 - TWS - 450000
# 412 - Printer - 950000
# 310 - Monitor - 1750000

# pilih menu : 4
# Program selesai.