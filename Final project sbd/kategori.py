from koneksi import db, cursor

def tambah_kategori():

    id_kategori = int(input("ID Kategori : "))
    nama = input("Nama Kategori : ")

    sql = """
    INSERT INTO kategori
    (id_kategori, nama_kategori)
    VALUES (%s,%s)
    """

    data = (id_kategori, nama)

    cursor.execute(sql, data)
    db.commit()

    print("Kategori berhasil ditambahkan")
    
# TAMPIL KATEGORI
def tampil_kategori():

    sql = "SELECT * FROM kategori"

    cursor.execute(sql)

    hasil = cursor.fetchall()

    print("\n=== DATA KATEGORI ===")

    for x in hasil:
        print(x)


# UPDATE KATEGORI
def update_kategori():

    print("\n=== DAFTAR KATEGORI ===")

    cursor.execute("""
    SELECT id_kategori, nama_kategori
    FROM kategori
    """)

    for x in cursor.fetchall():
        print(x)

    id_kategori = int(input("\nID Kategori : "))
    nama_baru = input("Nama Kategori Baru : ")

    cursor.execute("""
    UPDATE kategori
    SET nama_kategori=%s
    WHERE id_kategori=%s
    """, (nama_baru, id_kategori))

    db.commit()

    print("Kategori berhasil diupdate")


# HAPUS KATEGORI
def hapus_kategori():

    print("\n=== DAFTAR KATEGORI ===")

    cursor.execute("""
    SELECT id_kategori, nama_kategori
    FROM kategori
    """)

    for x in cursor.fetchall():
        print(x)

    id_kategori = int(input("\nID Kategori yang akan dihapus : "))

    cursor.execute("""
    DELETE FROM kategori
    WHERE id_kategori=%s
    """, (id_kategori,))

    db.commit()

    print("Kategori berhasil dihapus")