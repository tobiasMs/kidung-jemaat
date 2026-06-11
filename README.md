# Kidung Scrapping

[English](#english) | [Bahasa Indonesia](#bahasa-indonesia)

<a name="english"></a>
## English

This project is a simple Python-based scraper to retrieve lyrics of church hymns (kidung) from the [alkitab.app](https://alkitab.app) website. The scraping results are saved in JSON format for each hymn book.

## Features

- Supports scraping for various hymn books:
  - **KJ**: Kidung Jemaat
  - **PKJ**: Pelengkap Kidung Jemaat
  - **KPJ**: Kidung Pasamuan Jawi
  - **NKB**: Nyanyian Kidung Baru
  - **KPKA**: Kidung Pasamuan Kristen Anyar
  - **KPKL**: Kidung Pasamuan Kristen Lawas
- Handles song numbers with suffixes (e.g., 30A, 30B, etc.).
- Retrieves song metadata such as title and key signature.
- Neatly structured data in JSON format.
- Retry logic to handle connection issues or timeouts.
- Periodic saving (every 10 numbers) to prevent data loss in case of interruption.

## Prerequisites

Before running this script, ensure you have installed Python and the required libraries:

```bash
pip install requests beautifulsoup4
```

## How to Use

1. Clone this repository.
2. Run the Python script:
   ```bash
   python kidung-scrapping.py
   ```
3. The script will start downloading song data for each configured book.
4. Results will be saved in `.json` files corresponding to the book code (e.g., `kj.json`, `nkb.json`, etc.).

## Configuration

You can change the list of books to be scraped or the maximum song number limit in the `target_books` section inside `kidung-scrapping.py`:

```python
target_books = {
    "KJ": 500,
    "PKJ": 350,
    "KPJ": 500,
    "NKB": 250,
    "KPKA": 380,
    "KPKL": 380,
}
```

## JSON Data Structure

Each JSON file contains a list of objects with the following structure:

```json
[
  {
    "book_code": "KJ",
    "number": "1",
    "judul": "KJ 1 Haleluya, Pujilah",
    "nada_dasar": "1=F 4/4",
    "verses": [
      {
        "bait": "1",
        "baris": [
          "Langit, buana semesta patut memuji kuasaNya,",
          "karna berkatNya tak henti, limpah kasihNya tak terperi."
        ]
      }
    ]
  }
]
```

### Field Descriptions:
- `book_code`: Hymn book code.
- `number`: Song number (can include suffixes like "30A").
- `judul`: Full song title.
- `nada_dasar`: Key signature and time signature info (if available).
- `verses`: Array containing song verses.
    - `bait`: Verse number (can be `null` for non-numbered parts like refrain or intro).
    - `baris`: Array of strings containing song lyrics per line.

## Disclaimer

This script is created for educational and personal use only. Please be mindful when scraping and respect the usage policies of the target website.

---

<a name="bahasa-indonesia"></a>
## Bahasa Indonesia

Project ini adalah scraper sederhana berbasis Python untuk mengambil data lirik lagu gerejawi (kidung) dari situs [alkitab.app](https://alkitab.app). Hasil scraping disimpan dalam format JSON untuk setiap buku kidung.

## Fitur

- Mendukung scraping berbagai buku kidung:
  - **KJ**: Kidung Jemaat
  - **PKJ**: Pelengkap Kidung Jemaat
  - **KPJ**: Kidung Pasamuan Jawi
  - **NKB**: Nyanyian Kidung Baru
  - **KPKA**: Kidung Pasamuan Kristen Anyar
  - **KPKL**: Kidung Pasamuan Kristen Lawas
- Menangani nomor lagu dengan suffix (misal: 30A, 30B, dsb).
- Mengambil metadata lagu seperti judul dan nada dasar.
- Struktur data yang rapi dalam format JSON.
- Logika *retry* untuk menangani gangguan koneksi atau *timeout*.
- Penyimpanan berkala (setiap 10 nomor) untuk mencegah kehilangan data jika terjadi interupsi.

## Prasyarat

Sebelum menjalankan script ini, pastikan Anda telah menginstal Python dan library yang diperlukan:

```bash
pip install requests beautifulsoup4
```

## Cara Penggunaan

1. Clone repository ini.
2. Jalankan script Python:
   ```bash
   python kidung-scrapping.py
   ```
3. Script akan mulai mendownload data lagu untuk setiap buku yang dikonfigurasi.
4. Hasil akan disimpan dalam file `.json` sesuai nama kode bukunya (misal: `kj.json`, `nkb.json`, dll).

## Konfigurasi

Anda dapat mengubah daftar buku yang ingin di-scrape atau batas maksimal nomor lagu pada bagian `target_books` di dalam file `kidung-scrapping.py`:

```python
target_books = {
    "KJ": 500,
    "PKJ": 350,
    "KPJ": 500,
    "NKB": 250,
    "KPKA": 380,
    "KPKL": 380,
}
```

## Struktur Data JSON

Setiap file JSON berisi daftar objek dengan struktur sebagai berikut:

```json
[
  {
    "book_code": "KJ",
    "number": "1",
    "judul": "KJ 1 Haleluya, Pujilah",
    "nada_dasar": "1=F 4/4",
    "verses": [
      {
        "bait": "1",
        "baris": [
          "Langit, buana semesta patut memuji kuasaNya,",
          "karna berkatNya tak henti, limpah kasihNya tak terperi."
        ]
      }
    ]
  }
]
```

### Keterangan Field:
- `book_code`: Kode buku kidung.
- `number`: Nomor lagu (bisa menyertakan suffix seperti "30A").
- `judul`: Judul lengkap lagu.
- `nada_dasar`: Informasi nada dasar dan birama (jika tersedia).
- `verses`: Array yang berisi bait-bait lagu.
    - `bait`: Nomor bait lagu (bisa bernilai `null` jika merupakan bagian tanpa nomor seperti refrain atau pembuka).
    - `baris`: Array string yang berisi lirik lagu per baris.


## Disclaimer

Script ini dibuat hanya untuk tujuan pembelajaran dan penggunaan pribadi. Harap bijak dalam melakukan scrapping dan perhatikan kebijakan penggunaan layanan dari situs target.
