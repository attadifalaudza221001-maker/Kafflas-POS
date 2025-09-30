import datetime  # 📅 Import modul datetime untuk menampilkan tanggal & waktu pada struk

# 🔹 Membuat class Kasir untuk mengatur transaksi
class Kasir:
    def __init__(self):  # ✅ Konstruktor untuk inisialisasi objek Kasir
        self.items = []  # 🛒 Menyimpan daftar item yang dibeli
        self.total = 0   # 💰 Menyimpan total harga belanjaan
        
        # 📋 Daftar barang yang tersedia (kode, nama, harga)
        self.daftar_barang = {
            "001": {"nama": "Americano", "harga": 20000},
            "002": {"nama": "Piccolo", "harga": 22000},
            "003": {"nama": "Cappucino", "harga": 26000},
            "004": {"nama": "Cafe latte", "harga": 24000},
            "005": {"nama": "Black sunkist", "harga": 28000},
            "006": {"nama": "Caramel macchiato", "harga": 25000},
            "007": {"nama": "Buttercreme Latte", "harga": 29000},
            "008": {"nama": "Biscoff latte", "harga": 27000}
        }

    # 🔹 Menampilkan daftar menu makanan
    def tampilkan_menu(self):
        print("\n" + "="*50)
        print("           DAFTAR MENU KOPI")
        print("="*50)
        print(f"{'Kode':<6} {'Nama Barang':<20} {'Harga':>10}")
        print("-"*50)
        for kode, info in self.daftar_barang.items():  # 🔄 Loop semua item menu
            print(f"{kode:<6} {info['nama']:<20} Rp {info['harga']:>8,}")
        print("="*50)

    # 🔹 Menambahkan item ke keranjang
    def tambah_item(self, kode_barang, jumlah):
        if kode_barang in self.daftar_barang:  # ✅ Mengecek apakah kode barang ada
            nama = self.daftar_barang[kode_barang]["nama"]
            harga = self.daftar_barang[kode_barang]["harga"]
            subtotal = harga * jumlah  # 💰 Hitung subtotal (harga * jumlah)

            item_exists = False
            for item in self.items:  # 🔄 Cek apakah barang sudah ada di keranjang
                if item["kode"] == kode_barang:
                    item["jumlah"] += jumlah  # ➕ Tambah jumlah
                    item["subtotal"] += subtotal  # ➕ Tambah subtotal
                    item_exists = True
                    break

            if not item_exists:  # ➕ Jika barang belum ada, tambahkan ke keranjang
                self.items.append({
                    "kode": kode_barang,
                    "nama": nama,
                    "harga": harga,
                    "jumlah": jumlah,
                    "subtotal": subtotal
                })

            self.total += subtotal  # 💰 Tambahkan ke total belanja
            print(f"✓ {nama} x{jumlah} berhasil ditambahkan")
            return True
        else:
            print("❌ Kode barang tidak ditemukan!")  # ⚠️ Jika kode salah
            return False

    # 🔹 Menampilkan isi keranjang
    def tampilkan_keranjang(self):
        if not self.items:  # ❌ Jika keranjang kosong
            print("\n📦 Keranjang belanja kosong")
            return

        print("\n" + "="*70)
        print("                    KERANJANG BELANJA")
        print("="*70)
        print(f"{'No':<3} {'Nama':<20} {'Harga':>12} {'Qty':>5} {'Subtotal':>15}")
        print("-"*70)

        for i, item in enumerate(self.items, 1):  # 🔄 Menampilkan semua item
            print(f"{i:<3} {item['nama']:<20} Rp {item['harga']:>8,} {item['jumlah']:>5} Rp {item['subtotal']:>12,}")

        print("-"*70)
        print(f"{'TOTAL':<31} : Rp {self.total:>12,}")  # 💰 Total akhir
        print("="*70)

    # 🔹 Menghapus item dari keranjang
    def hapus_item(self, nomor):
        if 1 <= nomor <= len(self.items):  # ✅ Cek nomor valid
            item = self.items.pop(nomor - 1)  # 🗑 Hapus item berdasarkan nomor
            self.total -= item["subtotal"]  # 💰 Kurangi total
            print(f"✓ {item['nama']} berhasil dihapus dari keranjang")
            return True
        else:
            print("❌ Nomor item tidak valid!")  # ⚠️ Jika nomor salah
            return False

    # 🔹 Menghitung kembalian
    def hitung_kembalian(self, uang_bayar):
        if uang_bayar >= self.total:  # ✅ Jika uang cukup
            return uang_bayar - self.total
        else:
            return -1  # ❌ Jika uang kurang

    # 🔹 Mencetak struk pembayaran
    def cetak_struk(self, uang_bayar, kembalian):
        waktu = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")  # 📅 Tanggal & waktu

        print("\n" + "="*50)
        print("              STRUK PEMBAYARAN")
        print("              Kafflas CoffeeShop")
        print("        Perum. Mutiara Persada Wonosobo")
        print("="*50)
        print(f"Tanggal: {waktu}")
        print("-"*50)

        for i, item in enumerate(self.items, 1):  # 🔄 Menampilkan daftar belanja di struk
            print(f"{i}. {item['nama']}")
            print(f"   {item['jumlah']:>2} x Rp {item['harga']:>8,} = Rp {item['subtotal']:>10,}")

        print("-"*50)
        print(f"{'Total':<15}: Rp {self.total:>12,}")       # 💰 Total belanja
        print(f"{'Uang Bayar':<15}: Rp {uang_bayar:>12,}")  # 💵 Uang dibayar
        print(f"{'Kembalian':<15}: Rp {kembalian:>12,}")    # 💸 Kembalian
        print("="*50)
        print("    Terima kasih atas kunjungan Anda!")  # 🙏 Pesan terima kasih
        print("           Selamat menikmati!")
        print("="*50)

    # 🔹 Reset transaksi (kosongkan keranjang)
    def reset_transaksi(self):
        self.items = []  # 🗑 Kosongkan daftar belanja
        self.total = 0   # 💰 Reset total
        print("✓ Transaksi berhasil direset")

# 🔹 Program utama
def main():
    kasir = Kasir()  # 🏪 Membuat objek kasir

    print("🏪 SELAMAT DATANG DI SISTEM KASIR ")

    while True:  # 🔄 Loop menu utama
        print("\n📋 MENU UTAMA:")
        print("1. Tampilkan Daftar Menu")
        print("2. Tambah Item ke Keranjang")
        print("3. Lihat Keranjang")
        print("4. Hapus Item dari Keranjang")
        print("5. Proses Pembayaran")
        print("6. Reset Transaksi")
        print("7. Keluar")

        try:
            pilihan = input("\nPilih menu (1-7): ").strip()  # 🎯 Input pilihan menu

            if pilihan == "1":
                kasir.tampilkan_menu()  # 📋 Tampilkan daftar menu

            elif pilihan == "2":
                kasir.tampilkan_menu()  # 📋 Tampilkan menu dulu
                kode = input("\nMasukkan kode barang: ").strip()
                try:
                    jumlah = int(input("Masukkan jumlah: "))  # 🔢 Input jumlah
                    if jumlah > 0:
                        kasir.tambah_item(kode, jumlah)  # ➕ Tambah item
                    else:
                        print("❌ Jumlah harus lebih dari 0!")
                except ValueError:
                    print("❌ Jumlah harus berupa angka!")

            elif pilihan == "3":
                kasir.tampilkan_keranjang()  # 🛒 Lihat keranjang

            elif pilihan == "4":
                kasir.tampilkan_keranjang()  # 🛒 Lihat keranjang dulu
                if kasir.items:  # ✅ Jika keranjang tidak kosong
                    try:
                        nomor = int(input("Masukkan nomor item yang akan dihapus: "))
                        kasir.hapus_item(nomor)  # 🗑 Hapus item
                    except ValueError:
                        print("❌ Nomor harus berupa angka!")

            elif pilihan == "5":
                if not kasir.items:  # ❌ Jika keranjang kosong
                    print("❌ Keranjang kosong! Tambahkan item terlebih dahulu.")
                else:
                    kasir.tampilkan_keranjang()  # 🛒 Tampilkan keranjang
                    try:
                        uang_bayar = int(input(f"\nTotal: Rp {kasir.total:,}\nMasukkan uang bayar: Rp "))
                        kembalian = kasir.hitung_kembalian(uang_bayar)  # 💸 Hitung kembalian

                        if kembalian >= 0:  # ✅ Jika uang cukup
                            kasir.cetak_struk(uang_bayar, kembalian)  # 🧾 Cetak struk

                            lanjut = input("\nLakukan transaksi baru? (y/n): ").lower()
                            if lanjut == 'y':
                                kasir.reset_transaksi()  # 🔄 Reset transaksi
                            else:
                                break
                        else:
                            print(f"❌ Uang tidak cukup! Kurang Rp {abs(kembalian):,}")
                    except ValueError:
                        print("❌ Uang bayar harus berupa angka!")

            elif pilihan == "6":
                if kasir.items:  # ✅ Jika ada transaksi
                    konfirmasi = input("Yakin ingin reset transaksi? (y/n): ").lower()
                    if konfirmasi == 'y':
                        kasir.reset_transaksi()  # 🔄 Reset transaksi
                else:
                    print("❌ Tidak ada transaksi untuk direset")

            elif pilihan == "7":
                print("👋 Terima kasih telah menggunakan sistem kasir!")  # 🙏 Keluar
                break

            else:
                print("❌ Pilihan tidak valid! Silakan pilih 1-7.")  # ⚠️ Jika input salah

        except KeyboardInterrupt:  # ⌨️ Jika user menekan Ctrl+C
            print("\n\n👋 Program dihentikan. Terima kasih!")
            break
        except Exception as e:  # ⚠️ Menangani error lain
            print(f"❌ Terjadi kesalahan: {e}")

# 🔹 Menjalankan program utama
if __name__ == "__main__":
    main()
