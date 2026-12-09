# Hands-on Pertemuan 11: FastAPI

| | |
|---|---|
| **Nama** | Qinthafa Treza Aimar |
| **NIM** | 124140155 |
| **Kelas** | RA |
| **A** (digit terakhir NIM) | 5, jadi batas bawaan GET `/matkul` = 5 + A = **10** |
| **B** (digit kedua dari belakang) | 5 (tidak dipakai di soal) |

## Isi

```
starter/          Tingkat 1-3: semua di main.py
pengayaan/        Soal 4: APIRouter + dependency X-Kunci
tingkat3_nextjs.md  contoh kode sisi Next.js (Soal 3.1 dan 3.2)
```

## Menjalankan

```bash
python -m venv venv
venv\Scripts\activate           # Windows
pip install -r starter/requirements.txt

cd starter                      # atau: cd pengayaan
fastapi dev main.py
```

Buka `http://localhost:8000/docs` untuk mencoba setiap endpoint.

## Ringkasan endpoint

| Method | URL | Hasil |
|---|---|---|
| GET | `/matkul?sks=3&batas=2` | 200, daftar (disaring dan dibatasi) |
| GET | `/matkul/{kode}` | 200 / 404 |
| POST | `/matkul` | 201 / 409 (kode ada) / 422 (data tidak valid) |
| PUT | `/matkul/{kode}` | 200 / 404 / 422 |
| DELETE | `/matkul/{kode}` | 204 / 404 |

Aturan validasi: `kode` berpola `IF00-00000`, `nama` minimal 3 huruf, `sks` 1 sampai 6.
Pada versi `pengayaan/`, POST, PUT, dan DELETE wajib header `X-Kunci: rahasia-124140155` (401 bila salah).
