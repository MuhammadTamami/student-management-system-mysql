
#database
#method tambah mahasiswa
#lihat_mahasiswa
#hapus mahasiswa

import mysql.connector

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "",
    database = "student_db"
)

cursor = connection.cursor()

class MahasiswaManager:
    def __init__(self):
        self.list_mahasiswa = []
        
    def tambah_mahasiswa(self):
        nama = input("Masukkan nama mahasiswa : ")
        umur = int(input("Masukkan umur anda : "))
        jurusan = input("Masukkan jurusan anda : ")
        
        sql = ("INSERT INTO mahasiswa (nama, umur, jurusan) VALUES(%s, %s, %s)")
        values = (nama, umur, jurusan)
        cursor.execute(sql, values)
        connection.commit()
        print("Data mahasiswa berhasil ditambahkan")
        
    def lihat_mahasiswa(self):
        
        sql = ("SELECT * FROM mahasiswa")
        
        cursor.execute(sql)
        data = cursor.fetchall()
        
        if not data:
            print("Data Mahasiswa masih kosong")
            return
        
        for i, mahasiswa in enumerate (data,start=1):
            print(f"\n==== Mahasiswa {i} =====")
            print("Nama : ", mahasiswa[1])
            print("Umur : ", mahasiswa[2])
            print("Jurusan : ", mahasiswa[3])
            
    def cari_mahasiswa(self):
        nama_mahasiswa = input("Masukkan nama mahasiswa yang ingin di-cari : ")
        
        sql = ("SELECT * FROM mahasiswa WHERE nama = %s ")
        values = (nama_mahasiswa,)
        cursor.execute(sql, values)
        data = cursor.fetchone()
        
        if data:
            print("Data Mahasiswa ditemukan")
            print("Nama : ", data[1])
            print("Umur : ", data[2])
            print("Jurusan : ", data[3])
        else:
            print("Data tidak ditemukan")
            return
        
    def update_mahasiswa(self):
        nama_mahasiswa = input("Masukkan nama mahasiswa yang ingin diupdate : ")
        
        ditemukan = False
        
        sql = ("SELECT * FROM mahasiswa WHERE nama = %s")
        values = (nama_mahasiswa,)
        
        cursor.execute(sql, values)
        data = cursor.fetchone()
        
        if data:
                ditemukan = True
                print("\n === Pilih Perubahan === ")
                print("1. Rubah Nama ")
                print("2. Rubah Umur ")
                print("3. Rubah Jurusan ")
                print("4. Exit ")
                
                pilihan = int(input("Masukkan pilihan : "))
                
                if pilihan == 1:
                    nama_baru = input("Masukkan nama mahasiswa yang baru : ")
                    sql_update = ("UPDATE mahasiswa SET nama = %s WHERE nama = %s")
                    values_update = (nama_baru, nama_mahasiswa)
                    cursor.execute(sql_update, values_update)
                    connection.commit()
                    print("Data berhasil dirubah")
                elif pilihan == 2:
                    umur_baru = int(input("Masukkan umur yang baru : "))
                    sql_update = ("UPDATE mahasiswa SET umur = %s WHERE nama = %s")
                    values_update = (umur_baru, nama_mahasiswa )
                    cursor.execute(sql_update, values_update)
                    connection.commit()
                    print("Data berhasil dirubah")
                elif pilihan == 3:
                    jurusan_baru = input("Masukkan jurusan baru : ")
                    sql_update = ("UPDATE mahasiswa SET jurusan = %s WHERE nama = %s")
                    values_update = (jurusan_baru, nama_mahasiswa)
                    cursor.execute(sql_update, values_update)
                    connection.commit()
                    print("Data berhasil dirubah")
                elif pilihan == 4:
                    return
            
        if ditemukan == False:
            print("Nama mahasiswa tidak ditemukan")
        
    def hapus_mahasiswa(self):
        nama_mahasiswa = input("Masukkan nama mahasiswa yang ingin dihapus : ")
        
        ditemukan = False
        
        sql = ("SELECT * FROM mahasiswa WHERE nama = %s")
        values = (nama_mahasiswa,)
        cursor.execute(sql, values)
        data = cursor.fetchone()
        
        if data:
            ditemukan = True
            sql = ("DELETE FROM where nama = %s")
            values = (nama_mahasiswa, )
            cursor.execute(sql, values)
            print("Data mahasiswa berhasil dihapus")
            
        if ditemukan == False:
            print("Data Mahasiswa tidak ditemukan")
            

class Mahasiswa:
    def __init__(self, nama, umur, jurusan):
        self.nama = nama
        self.umur = umur
        self.jurusan = jurusan


manager = MahasiswaManager()

print(f"\n======= HALAMAN LOGIN =========")
username = input("Masukkan username : ")
password = input("Masukkan password : ")

sql = ("SELECT * FROM users WHERE username = %s AND password = %s ")
values = (username, password)
cursor.execute(sql, values)
data = cursor.fetchone()

if data:
    print("Login Berhasil")
    print(f"Selamat datang {username}")

    while True :
        print("\n === Menu Mahasiswa ===")
        print(" 1. Tambah Mahasiswa ")
        print(" 2. Lihat Mahasiswa ")
        print(" 3. Cari Mahasiswa ")
        print(" 4. Update Mahasiswa ")
        print(" 5. Hapus Mahasiswa ")
        print(" 6. Exit ")
        
        pilihan = int(input("Masukkan pilihan anda : "))
        
        if pilihan == 1:
            manager.tambah_mahasiswa()
        elif pilihan == 2:
            manager.lihat_mahasiswa()
        elif pilihan == 3:
            manager.cari_mahasiswa()
        elif pilihan == 4:
            manager.update_mahasiswa()
        elif pilihan == 5:
            manager.hapus_mahasiswa()
        elif pilihan == 6:
            break
        
else:
    print("Username atau Password Salah")