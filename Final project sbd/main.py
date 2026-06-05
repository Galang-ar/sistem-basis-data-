from kategori import *
from supplier import *
from barang import *
from pelanggan import *
from transaksi import *

while True:

    print("""
    ===== TOKO ONLINE =====

    ===== KATEGORI =====
    1. Tambah Kategori
    2. Tampil Kategori
    3. Update Kategori
    4. Hapus Kategori

    ===== SUPPLIER =====
    5. Tambah Supplier
    6. Tampil Supplier
    7. Update Supplier
    8. Hapus Supplier

    ===== BARANG =====
    9. Tambah Barang
    10. Tampil Barang
    11. Update Barang
    12. Hapus Barang

    ===== PELANGGAN =====
    13. Tambah Pelanggan
    14. Tampil Pelanggan
    15. Update Pelanggan
    16. Hapus Pelanggan

    ===== TRANSAKSI =====
    17. Buat Transaksi
    18. Tampil Transaksi
    19. Hapus Transaksi

    20. Keluar
    """)

    pilih = input("Pilih Menu : ")

    # KATEGORI
    if pilih == "1":
        tambah_kategori()

    elif pilih == "2":
        tampil_kategori()

    elif pilih == "3":
        update_kategori()

    elif pilih == "4":
        hapus_kategori()

    # SUPPLIER
    elif pilih == "5":
        tambah_supplier()

    elif pilih == "6":
        tampil_supplier()

    elif pilih == "7":
        update_supplier()

    elif pilih == "8":
        hapus_supplier()

    # BARANG
    elif pilih == "9":
        tambah_barang()

    elif pilih == "10":
        tampil_barang()

    elif pilih == "11":
        update_barang()

    elif pilih == "12":
        hapus_barang()

    # PELANGGAN
    elif pilih == "13":
        tambah_pelanggan()

    elif pilih == "14":
        tampil_pelanggan()

    elif pilih == "15":
        update_pelanggan()

    elif pilih == "16":
        hapus_pelanggan()

    # TRANSAKSI
    elif pilih == "17":
        beli_barang()

    elif pilih == "18":
        tampil_transaksi()
        
    elif pilih == "19":
        hapus_transaksi()

    elif pilih == "20":
        break

    else:
        print("Menu tidak tersedia")