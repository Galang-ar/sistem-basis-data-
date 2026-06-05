from koneksi import db, cursor

def tambah_pelanggan():

    id_pelanggan = int(input("ID Pelanggan : "))
    nama = input("Nama Pelanggan : ")
    alamat = input("Alamat : ")
    telp = input("No Telp : ")

    sql = """
    INSERT INTO pelanggan
    (
        id_pelanggan,
        nama_pelanggan,
        alamat_pelanggan,
        no_telp
    )
    VALUES (%s,%s,%s,%s)
    """

    data = (
        id_pelanggan,
        nama,
        alamat,
        telp
    )

    cursor.execute(sql, data)
    db.commit()

    print("Pelanggan berhasil ditambahkan")


# TAMPIL PELANGGAN
def tampil_pelanggan():

    sql = "SELECT * FROM pelanggan"

    cursor.execute(sql)

    hasil = cursor.fetchall()

    print("\n=== DATA PELANGGAN ===")

    for x in hasil:
        print(x)


# UPDATE PELANGGAN
def update_pelanggan():

    id_pelanggan = int(input("ID Pelanggan : "))

    nama = input("Nama Baru : ")
    alamat = input("Alamat Baru : ")
    telp = input("No Telp Baru : ")

    sql = """
    UPDATE pelanggan
    SET nama_pelanggan=%s,
        alamat_pelanggan=%s,
        no_telp=%s
    WHERE id_pelanggan=%s
    """

    data = (
        nama,
        alamat,
        telp,
        id_pelanggan
    )

    cursor.execute(sql, data)
    db.commit()

    print("Pelanggan berhasil diupdate")


# HAPUS PELANGGAN
def hapus_pelanggan():

    id_pelanggan = int(input("ID Pelanggan : "))

    sql = """
    DELETE FROM pelanggan
    WHERE id_pelanggan=%s
    """

    data = (id_pelanggan,)

    cursor.execute(sql, data)
    db.commit()

    print("Pelanggan berhasil dihapus")