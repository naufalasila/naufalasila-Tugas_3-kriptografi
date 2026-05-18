import hashlib

def main():
    """
    Program Pendeteksi Integritas Data Menggunakan Hash MD5.
    Memenuhi kriteria tugas Kriptografi untuk No Urut 16-Selesai.
    """
    
    print("======================================================")
    print("   PROGRAM PENDETEKSI INTEGRITAS DATA (MD5 HASH)    ")
    print("======================================================")
    print("Program ini akan mendeteksi apakah suatu data teks")
    print("telah mengalami perubahan (modifikasi) atau tidak.\n")
    

    data_awal = input("Masukkan data awal (teks)         : ")
    
    hash_awal = hashlib.md5(data_awal.encode()).hexdigest()
    
    print("-" * 54)
    print("[*] Hash MD5 dari Data Awal berhasil dibuat & disimpan")
    print("-" * 54)
    
   
    data_baru = input("\nMasukkan data baru (uji uji)      : ")
    

    hash_baru = hashlib.md5(data_baru.encode()).hexdigest()
    

    print("\n======================================================")
    print("                HASIL PERBANDINGAN HASH               ")
    print("======================================================")
    print(f"Hash Data Awal : {hash_awal}")
    print(f"Hash Data Baru : {hash_baru}")
    print("------------------------------------------------------")
    
    
    if hash_awal == hash_baru:
        print("[STATUS] => Data tetap ASLI / TIDAK BERUBAH")
    else:
        print("[STATUS] => Data telah DIMODIFIKASI / BERUBAH")
        
    print("======================================================\n")

if __name__ == "__main__":
    main()
