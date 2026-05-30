import hashlib
import os

# Fungsi menghitung hash MD5
def calculate_md5(filename):

    md5 = hashlib.md5()

    with open(filename, "rb") as file:

        while True:

            chunk = file.read(4096)

            if not chunk:
                break

            md5.update(chunk)

    return md5.hexdigest()


# Fungsi menghitung hash SHA-256
def calculate_sha256(filename):

    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:

        while True:

            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


# Fungsi membandingkan file
def compare_files(file_original, file_modified):

    md5_original = calculate_md5(file_original)
    md5_modified = calculate_md5(file_modified)

    sha_original = calculate_sha256(file_original)
    sha_modified = calculate_sha256(file_modified)

    print("\n====================================")
    print("HASH FILE ASLI")
    print("====================================")

    print("MD5     :", md5_original)
    print("SHA-256 :", sha_original)

    print("\n====================================")
    print("HASH FILE MODIFIKASI")
    print("====================================")

    print("MD5     :", md5_modified)
    print("SHA-256 :", sha_modified)

    print("\n====================================")
    print("HASIL PERBANDINGAN")
    print("====================================")

    if md5_original == md5_modified:
        print("MD5      : FILE SAMA")
    else:
        print("MD5      : FILE BERUBAH")

    if sha_original == sha_modified:
        print("SHA-256  : FILE SAMA")
    else:
        print("SHA-256  : FILE BERUBAH")


# Informasi program
def program_info():

    print("\n====================================")
    print("INFORMASI PROGRAM")
    print("====================================")

    print("Program ini digunakan untuk:")
    print("- Menghasilkan hash MD5")
    print("- Menghasilkan hash SHA-256")
    print("- Membandingkan integritas file")
    print("- Mendeteksi perubahan isi file")


# Menu utama
while True:

    print("\n====================================")
    print(" HASH INTEGRITY CHECKER")
    print("====================================")
    print("1. Cek Integritas File")
    print("2. Informasi Program")
    print("3. Keluar")
    print("====================================")

    choice = input("Pilih menu : ")

    # Menu Cek Integritas
    if choice == "1":

        file_original = input(
            "\nMasukkan nama file asli : "
        )

        file_modified = input(
            "Masukkan nama file modifikasi : "
        )

        if not os.path.exists(file_original):
            print("\nFile asli tidak ditemukan!")
            continue

        if not os.path.exists(file_modified):
            print("\nFile modifikasi tidak ditemukan!")
            continue

        compare_files(
            file_original,
            file_modified
        )

    # Menu Informasi
    elif choice == "2":

        program_info()

    # Keluar
    elif choice == "3":

        print("\nProgram selesai.")
        break

    else:

        print("\nPilihan tidak valid!")