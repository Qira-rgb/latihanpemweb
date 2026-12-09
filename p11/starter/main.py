"""Hands-on P11 (Tingkat 1-3): API KRS dengan FastAPI.

Nama : Qinthafa Treza Aimar
NIM  : 124140155  ->  A = 5 (digit terakhir), B = 5 (digit kedua dari belakang)
"""
from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

# Tingkat 3: izinkan halaman Next.js di localhost:3000 memanggil API ini.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

A = 5  # digit terakhir NIM 124140155
BATAS_BAWAAN = 5 + A  # = 10, sesuai soal 1.1

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


# ---------------------------------------------------------------- model ----
class MatkulUbah(BaseModel):
    """Isi yang boleh diubah lewat PUT (kode ada di URL, tidak diubah)."""

    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulIn(MatkulUbah):
    """Isi untuk POST: ditambah kode berpola IF00-00000."""

    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")


class MatkulOut(BaseModel):
    """Bentuk data yang dikirim balik ke klien (response_model)."""

    kode: str
    nama: str
    sks: int


# ------------------------------------------------------------ fungsi bantu --
def cari(kode: str) -> dict | None:
    """Mengembalikan mata kuliah dengan kode itu, atau None."""
    for mk in DATA:
        if mk["kode"] == kode:
            return mk
    return None


# ------------------------------------------------------------- endpoint ----
@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/halo/{nama}")
def halo(nama: str):
    """Path parameter: nilai di URL masuk ke argumen nama."""
    return {"pesan": f"Halo, {nama}!"}


# TODO 1 -------------------------------------------------------------------
@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int = BATAS_BAWAAN):
    """Daftar mata kuliah; ?sks=3 menyaring, ?batas=2 membatasi jumlah."""
    hasil = DATA
    if sks is not None:
        hasil = [mk for mk in hasil if mk["sks"] == sks]
    return hasil[:batas]


# TODO 2 -------------------------------------------------------------------
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    mk = cari(kode)
    if mk is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    return mk


# TODO 3 -------------------------------------------------------------------
@app.post("/matkul", status_code=201, response_model=MatkulOut)
def tambah_matkul(data: MatkulIn):
    if cari(data.kode) is not None:
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    baru = data.model_dump()
    DATA.append(baru)
    return baru


# TODO 4 -------------------------------------------------------------------
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulUbah):
    mk = cari(kode)
    if mk is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    mk.update(data.model_dump())
    return mk


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    mk = cari(kode)
    if mk is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    DATA.remove(mk)
    return Response(status_code=204)
