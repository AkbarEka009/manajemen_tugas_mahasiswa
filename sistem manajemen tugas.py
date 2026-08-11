from abc import ABC, abstractmethod



class Tugas(ABC):

    def __init__(self, id_tugas, judul, matkul, deadline):
        
        self.__id_tugas = id_tugas
        self.__judul = judul
        self.__matkul = matkul
        self.__deadline = deadline
        self.__status = "Belum Selesai"

   
    def get_id(self):
        return self.__id_tugas

    def get_judul(self):
        return self.__judul

    def get_matkul(self):
        return self.__matkul

    def get_deadline(self):
        return self.__deadline

    def get_status(self):
        return self.__status

    def selesai(self):
        self.__status = "Selesai"

    
    @abstractmethod
    def tampilkan(self):
        pass



class TugasIndividu(Tugas):

    
    def tampilkan(self):
        print("\n=== TUGAS INDIVIDU ===")
        print("ID       :", self.get_id())
        print("Judul    :", self.get_judul())
        print("Matkul   :", self.get_matkul().get_nama())
        print("Deadline :", self.get_deadline())
        print("Status   :", self.get_status())



class TugasKelompok(Tugas):

    
    def tampilkan(self):
        print("\n=== TUGAS KELOMPOK ===")
        print("ID       :", self.get_id())
        print("Judul    :", self.get_judul())
        print("Matkul   :", self.get_matkul().get_nama())
        print("Deadline :", self.get_deadline())
        print("Status   :", self.get_status())

        
class MataKuliah:

    def __init__(self, kode, nama, semester):
        self.__kode = kode
        self.__nama = nama
        self.__semester = semester

    def get_kode(self):
        return self.__kode

    def get_nama(self):
        return self.__nama

    def get_semester(self):
        return self.__semester


daftar_tugas = []


def tambah_tugas():

    print("\n1. Tugas Individu")
    print("2. Tugas Kelompok")

    jenis = input("Pilih jenis tugas : ")

    id_tugas = input("ID Tugas : ")
    judul = input("Judul Tugas : ")

    kode_matkul = input("Kode Mata Kuliah : ")
    nama_matkul = input("Nama Mata Kuliah : ")
    semester = input("Semester : ")

    matkul = MataKuliah(
        kode_matkul,
        nama_matkul,
        semester
    )

    deadline = input("Deadline : ")

    if jenis == "1":
        tugas = TugasIndividu(
            id_tugas,
            judul,
            matkul,
            deadline
        )

    elif jenis == "2":
        tugas = TugasKelompok(
            id_tugas,
            judul,
            matkul,
            deadline
        )

    else:
        print("Pilihan tidak valid")
        return

    daftar_tugas.append(tugas)

    print("Tugas berhasil ditambahkan")


def lihat_tugas():

    if len(daftar_tugas) == 0:
        print("Belum ada tugas")
        return

    for tugas in daftar_tugas:
        tugas.tampilkan()


def ubah_status():

    id_tugas = input("Masukkan ID tugas : ")

    for tugas in daftar_tugas:

        if tugas.get_id() == id_tugas:
            tugas.selesai()
            print("Status berhasil diubah")
            return

    print("Tugas tidak ditemukan")


def hapus_tugas():

    id_tugas = input("Masukkan ID tugas : ")

    for tugas in daftar_tugas:

        if tugas.get_id() == id_tugas:
            daftar_tugas.remove(tugas)
            print("Tugas berhasil dihapus")
            return

    print("Tugas tidak ditemukan")


while True:

    print("\n===== MANAJEMEN TUGAS MAHASISWA =====")
    print("1. Tambah Tugas")
    print("2. Lihat Tugas")
    print("3. Ubah Status")
    print("4. Hapus Tugas")
    print("5. Keluar")

    pilihan = input("Pilih menu : ")

    if pilihan == "1":
        tambah_tugas()

    elif pilihan == "2":
        lihat_tugas()

    elif pilihan == "3":
        ubah_status()

    elif pilihan == "4":
        hapus_tugas()

    elif pilihan == "5":
        print("Program selesai")
        break

    else:
        print("Menu tidak tersedia")