from koneksi import db, cursor

# TAMBAH BARANG
def tambah_barang():

    id_barang = int(input("ID Barang : "))
    nama = input("Nama Barang : ")
    harga = int(input("Harga Barang : "))
    stock = int(input("Stock Barang : "))

    print("\n=== DAFTAR KATEGORI ===")
    cursor.execute("""
    SELECT id_kategori, nama_kategori
    FROM kategori
    """)

    for x in cursor.fetchall():
        print(x)

    kategori = int(input("\nID Kategori : "))

    print("\n=== DAFTAR SUPPLIER ===")
    cursor.execute("""
    SELECT id_supplier, nama_supplier
    FROM supplier
    """)

    for x in cursor.fetchall():
        print(x)

    supplier = int(input("\nID Supplier : "))

    sql = """
    INSERT INTO barang
    (
        id_barang,
        nama_barang,
        harga_barang,
        stock_barang,
        kategori_id_kategori,
        supplier_id_supplier
    )
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    data = (
        id_barang,
        nama,
        harga,
        stock,
        kategori,
        supplier
    )

    cursor.execute(sql, data)
    db.commit()

    print("Barang berhasil ditambahkan")

# TAMPIL BARANG
def tampil_barang():

    sql = """
    SELECT
    barang.id_barang,
    barang.nama_barang,
    kategori.nama_kategori,
    barang.harga_barang,
    barang.stock_barang,
    supplier.nama_supplier

    FROM barang

    JOIN kategori
    ON barang.kategori_id_kategori =
    kategori.id_kategori

    JOIN supplier
    ON barang.supplier_id_supplier =
    supplier.id_supplier
    """

    cursor.execute(sql)

    hasil = cursor.fetchall()

    print("\n=== DATA BARANG ===")

    print("""
ID | Nama Barang | Kategori | Harga | Stock | Supplier
""")

    for x in hasil:
        print(x)

# UPDATE BARANG
def update_barang():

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

    nama = input("Nama Baru : ")
    harga = int(input("Harga Baru : "))
    stock = int(input("Stock Baru : "))

    print("\n=== DAFTAR KATEGORI ===")

    cursor.execute("""
    SELECT
        id_kategori,
        nama_kategori
    FROM kategori
    """)

    for x in cursor.fetchall():
        print(x)

    kategori = int(input("\nID Kategori Baru : "))

    print("\n=== DAFTAR SUPPLIER ===")

    cursor.execute("""
    SELECT
        id_supplier,
        nama_supplier
    FROM supplier
    """)

    for x in cursor.fetchall():
        print(x)

    supplier = int(input("\nID Supplier Baru : "))

    sql = """
    UPDATE barang
    SET nama_barang=%s,
        harga_barang=%s,
        stock_barang=%s,
        kategori_id_kategori=%s,
        supplier_id_supplier=%s
    WHERE id_barang=%s
    """

    data = (
        nama,
        harga,
        stock,
        kategori,
        supplier,
        id_barang
    )

    cursor.execute(sql, data)
    db.commit()

    if cursor.rowcount > 0:
        print("Barang berhasil diupdate")
    else:
        print("ID Barang tidak ditemukan")

# HAPUS BARANG
def hapus_barang():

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

    id_barang = int(input("\nID Barang yang akan dihapus : "))

    sql = """
    DELETE FROM barang
    WHERE id_barang=%s
    """

    data = (id_barang,)

    cursor.execute(sql, data)
    db.commit()

    if cursor.rowcount > 0:
        print("Barang berhasil dihapus")
    else:
        print("ID Barang tidak ditemukan")