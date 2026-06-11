import requests
from bs4 import BeautifulSoup
import json
import time
import re

# Menggunakan Session agar koneksi lebih efisien (re-use connection)
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
})

def fetch_song_data(book_code, song_number, retries=3):
    """
    Mengambil data lagu dengan cara scraping HTML dari alkitab.app.
    Menambahkan logika retry jika terjadi timeout.
    """
    url = f"https://alkitab.app/{book_code}/{song_number}"

    for attempt in range(retries):
        try:
            # Menaikkan timeout ke 15 detik agar lebih toleran terhadap koneksi lambat
            response = session.get(url, timeout=15)

            if response.status_code == 404:
                return "STOP"

            if response.status_code != 200:
                print(f" -> [HTTP Error {response.status_code}]", end="")
                return None

            soup = BeautifulSoup(response.text, 'html.parser')
            lagu_div = soup.find('div', class_='lagu')

            if not lagu_div:
                return None

            # 1. Ambil Judul
            judul_elem = lagu_div.find('div', class_='judul')
            title = judul_elem.get_text(strip=True) if judul_elem else f"{book_code} {song_number}"

            # 2. Ambil Nada Dasar Awal (jika ada di div nadaDasar)
            nada_dasar_elem = lagu_div.find('div', class_='nadaDasar')
            nada_dasar_list = []
            if nada_dasar_elem:
                nd_text = nada_dasar_elem.get_text(strip=True)
                if nd_text:
                    nada_dasar_list.append(nd_text)

            # 3. Ambil Bait dan Baris
            verses = []
            lirik_div = lagu_div.find('div', class_='lirik')

            if lirik_div:
                bait_elems = lirik_div.find_all('div', class_='bait')

                for b in bait_elems:
                    bait_no_elem = b.find('div', class_='bait-no')
                    bait_num = bait_no_elem.get_text(strip=True) if bait_no_elem else None

                    baris_elems = b.find_all('div', class_='baris')
                    lines = []

                    for bar in baris_elems:
                        text = bar.get_text(strip=True)
                        if not text:
                            continue

                        if "do=" in text.lower() or re.search(r'^[a-z]\)\s*do=', text.lower()):
                            nada_dasar_list.append(text)
                        else:
                            lines.append(text)

                    if lines or bait_num:
                        verses.append({
                            "bait": bait_num,
                            "baris": lines
                        })

            return {
                "book_code": book_code,
                "number": song_number,
                "judul": title,
                "nada_dasar": " / ".join(nada_dasar_list),
                "verses": verses
            }

        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
            if attempt < retries - 1:
                # Tunggu sebentar sebelum mencoba lagi
                time.sleep(2)
                continue
            else:
                print(f" -> [Gagal setelah {retries}x percobaan: {e}]", end="")
                return None
        except Exception as e:
            print(f" -> [Exception: {e}]", end="")
            return None

# =====================================================================
# KONFIGURASI DAFTAR BUKU YANG INGIN DI-SCRAPE
# =====================================================================
target_books = {
    "KJ": 500,
    "PKJ": 350,
    "KPJ": 500,
    "NKB": 250,
    "KPKA": 380,
    "KPKL": 380,
}
# target_books = {
#     "KJ": 5,
# }

# Mulai Proses Penarikan Data
for book, max_songs in target_books.items():
    print(f"\n=== MEMULAI SCRAPPING BUKU: {book} ===")
    book_songs = []
    
    filename = f"{book.lower()}.json"
    num = 1
    consecutive_empty = 0 # Untuk jaga-jaga jika ada gap nomor yang jauh
    
    while num <= max_songs:
        # 1. Coba nomor utama (misal: 30)
        print(f"Mengambil {book} Nomor {num}...", end="", flush=True)
        song_data = fetch_song_data(book, str(num))
        
        found_any_in_this_num = False
        
        if song_data and song_data != "STOP":
            book_songs.append(song_data)
            print(" [OK]", end="")
            found_any_in_this_num = True
            consecutive_empty = 0
        else:
            print(" [Kosong/Skip]", end="")
            
        # 2. Coba suffix A sampai F (misal: 30A, 30B, ...)
        for suffix in ['A', 'B', 'C', 'D', 'E', 'F']:
            sub_num = f"{num}{suffix}"
            print(f" {sub_num}...", end="", flush=True)
            song_data_sub = fetch_song_data(book, sub_num)
            
            if song_data_sub and song_data_sub != "STOP":
                book_songs.append(song_data_sub)
                print(" [OK]", end="")
                found_any_in_this_num = True
                consecutive_empty = 0
            else:
                # Kita tidak print "Kosong" untuk suffix agar log tidak terlalu berisik
                pass
        
        print("") # Baris baru setelah satu set nomor selesai
        
        # Simpan secara berkala setiap 10 nomor agar progress tidak hilang jika error
        if num % 10 == 0:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(book_songs, f, indent=4, ensure_ascii=False)
        
        # Logika Berhenti:
        # Jika API utama mengembalikan STOP (404) dan tidak ada A-F yang ditemukan
        if song_data == "STOP" and not found_any_in_this_num:
            # Kita hanya benar-benar berhenti jika sudah melewati angka max_songs
            # atau jika sudah 10 nomor berturut-turut benar-benar kosong
            if num >= max_songs:
                print(f" [Selesai: Mencapai Batas Akhir {book}]")
                break
            else:
                consecutive_empty += 1
                if consecutive_empty >= 10:
                    print(f" [Selesai: 10 nomor berturut-turut kosong]")
                    break

        num += 1
        # Jeda antar nomor
        time.sleep(0.1)

    # Simpan menjadi file JSON
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(book_songs, f, indent=4, ensure_ascii=False)

    print(f"=== BERHASIL MENYIMPAN: {filename} (Total: {len(book_songs)} lagu) ===\n")

print("Semua proses selesai! Semua file JSON siap digunakan.")
