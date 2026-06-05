from koneksi import db, cursor

def tambah_supplier():

    id_supplier = int(input("ID Supplier : "))
    nama = input("Nama Supplier : ")
    alamat = input("Alamat Supplier : ")
    telp = input("No Telp : ")

    sql = """
    INSERT INTO supplier
    (
        id_supplier,
        nama_supplier,
        alamat_supplier,
        no_telsp
    )
    VALUES (%s,%s,%s,%s)
    """

    data = (
        id_supplier,
        nama,
        alamat,
        telp
    )

    cursor.execute(sql, data)
    db.commit()

    print("Supplier berhasil ditambahkan")

# TAMPIL SUPPLIER
def tampil_supplier():

    sql = "SELECT * FROM supplier"

    cursor.execute(sql)

    hasil = cursor.fetchall()

    print("\n=== DATA SUPPLIER ===")

    for x in hasil:
        print(x)


# UPDATE SUPPLIER
def update_supplier():

    print("\n=== DAFTAR SUPPLIER ===")

    cursor.execute("""
    SELECT
        id_supplier,
        nama_supplier,
        alamat_supplier,
        no_telsp
    FROM supplier
    """)

    for x in cursor.fetchall():
        print(x)

    id_supplier = int(input("\nID Supplier : "))

    nama = input("Nama Supplier Baru : ")
    alamat = input("Alamat Baru : ")
    telp = input("No Telp Baru : ")

    sql = """
    UPDATE supplier
    SET nama_supplier=%s,
        alamat_supplier=%s,
        no_telsp=%s
    WHERE id_supplier=%s
    """

    data = (
        nama,
        alamat,
        telp,
        id_supplier
    )

    cursor.execute(sql, data)
    db.commit()

    if cursor.rowcount > 0:
        print("Supplier berhasil diupdate")
    else:
        print("ID Supplier tidak ditemukan")

# HAPUS SUPPLIER
def hapus_supplier():

    print("\n=== DAFTAR SUPPLIER ===")

    cursor.execute("""
    SELECT
        id_supplier,
        nama_supplier,
        alamat_supplier,
        no_telsp
    FROM supplier
    """)

    for x in cursor.fetchall():
        print(x)

    id_supplier = int(input("\nID Supplier yang akan dihapus : "))

    sql = """
    DELETE FROM supplier
    WHERE id_supplier=%s
    """

    data = (id_supplier,)

    cursor.execute(sql, data)
    db.commit()

    if cursor.rowcount > 0:
        print("Supplier berhasil dihapus")
    else:
        print("ID Supplier tidak ditemukan")