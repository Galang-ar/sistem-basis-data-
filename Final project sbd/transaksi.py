from koneksi import db, cursor
from datetime import date

# TAMBAH TRANSAKSI
def beli_barang():

    print("\n=== DAFTAR PELANGGAN ===")

    cursor.execute("""
    SELECT
        id_pelanggan,
        nama_pelanggan,
        alamat_pelanggan,
        no_telp
    FROM pelanggan
    """)

    for x in cursor.fetchall():
        print(x)

    id_pelanggan = int(input("\nID Pelanggan : "))

    total_transaksi = 0
    daftar_barang = []

    while True:

        print("\n=== DAFTAR BARANG ===")

        cursor.execute("""
        SELECT
            id_barang,
            nama_barang,
            harga_barang,
            stock_barang
        FROM barang
        """)

        for x in cursor.fetchall():
            print(x)

        id_barang = int(input("\nID Barang : "))
        jumlah = int(input("Jumlah Beli : "))

        cursor.execute("""
        SELECT harga_barang, stock_barang
        FROM barang
        WHERE id_barang=%s
        """, (id_barang,))

        hasil = cursor.fetchone()

        if hasil is None:
            print("Barang tidak ditemukan")
            continue

        harga = hasil[0]
        stock = hasil[1]

        if jumlah > stock:
            print("Stock tidak cukup")
            continue

        subtotal = harga * jumlah
        total_transaksi += subtotal

        daftar_barang.append(
            (id_barang, jumlah, subtotal)
        )

        stock_baru = stock - jumlah

        cursor.execute("""
        UPDATE barang
        SET stock_barang=%s
        WHERE id_barang=%s
        """, (
            stock_baru,
            id_barang
        ))

        lagi = input(
            "\nTambah barang lagi? (Y/N) : "
        ).upper()

        if lagi == "N":
            break

    sql_transaksi = """
    INSERT INTO transaksi
    (
        pelanggan_id_pelanggan,
        total_harga,
        tanggal_transaksi
    )
    VALUES (%s,%s,%s)
    """

    cursor.execute(sql_transaksi, (
        id_pelanggan,
        total_transaksi,
        date.today()
    ))

    id_transaksi = cursor.lastrowid

    for barang in daftar_barang:

        cursor.execute("""
        INSERT INTO detail_transaksi
        (
            id_transaksi,
            id_barang,
            jumlah_barang,
            subtotal
        )
        VALUES (%s,%s,%s,%s)
        """, (
            id_transaksi,
            barang[0],
            barang[1],
            barang[2]
        ))

    db.commit()

    print("Transaksi berhasil")

# TAMPIL TRANSAKSI
def tampil_transaksi():

    sql = """
    SELECT
        t.id_transaksi,
        p.nama_pelanggan,
        b.nama_barang,
        d.jumlah_barang,
        d.subtotal,
        t.total_harga,
        t.tanggal_transaksi

    FROM transaksi t

    JOIN pelanggan p
    ON t.pelanggan_id_pelanggan =
       p.id_pelanggan

    JOIN detail_transaksi d
    ON t.id_transaksi =
       d.id_transaksi

    JOIN barang b
    ON d.id_barang =
       b.id_barang

    ORDER BY t.id_transaksi
    """

    cursor.execute(sql)

    hasil = cursor.fetchall()

    transaksi_lama = None

    print("\n=== DATA TRANSAKSI ===")

    for row in hasil:

        if transaksi_lama != row[0]:

            print("\n---------------------------")
            print("ID Transaksi :", row[0])
            print("Pelanggan    :", row[1])
            print("Tanggal      :", row[6])
            print("Total        :", row[5])
            print("Barang :")

            transaksi_lama = row[0]

        print(
            f"- {row[2]} | Qty: {row[3]} | Subtotal: {row[4]}"
        )

# HAPUS TRANSAKSI
def hapus_transaksi():

    id_transaksi = int(
        input("ID Transaksi yang akan dihapus : ")
    )

    cursor.execute("""
    SELECT *
    FROM transaksi
    WHERE id_transaksi=%s
    """, (id_transaksi,))

    transaksi = cursor.fetchone()

    if transaksi is None:
        print("Transaksi tidak ditemukan")
        return

    konfirmasi = input(
        "Yakin ingin menghapus transaksi? (Y/N) : "
    ).upper()

    if konfirmasi != "Y":
        print("Penghapusan dibatalkan")
        return

    cursor.execute("""
    SELECT
        id_barang,
        jumlah_barang
    FROM detail_transaksi
    WHERE id_transaksi=%s
    """, (id_transaksi,))

    detail = cursor.fetchall()

    for barang in detail:

        id_barang = barang[0]
        jumlah = barang[1]

        cursor.execute("""
        UPDATE barang
        SET stock_barang = stock_barang + %s
        WHERE id_barang=%s
        """, (
            jumlah,
            id_barang
        ))

    cursor.execute("""
    DELETE FROM detail_transaksi
    WHERE id_transaksi=%s
    """, (id_transaksi,))

    cursor.execute("""
    DELETE FROM transaksi
    WHERE id_transaksi=%s
    """, (id_transaksi,))

    db.commit()

    print("Transaksi berhasil dihapus")