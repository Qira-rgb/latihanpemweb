"""Router mata kuliah: semua endpoint /matkul dikumpulkan di sini."""
from fastapi import APIRouter, Depends, HTTPException, Response
from pydantic import BaseModel, Field

from data import DATA
from dependencies import wajib_kunci

A = 5  # digit terakhir NIM 124140155
BATAS_BAWAAN = 5 + A

router = APIRouter(prefix="/matkul", tags=["Mata kuliah"])


class MatkulUbah(BaseModel):
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulIn(MatkulUbah):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")


def cari(kode: str) -> dict | None:
    for mk in DATA:
        if mk["kode"] == kode:
            return mk
    return None


# GET boleh tanpa kunci; POST, PUT, DELETE wajib X-Kunci.
@router.get("")
def daftar_matkul(sks: int | None = None, batas: int = BATAS_BAWAAN):
    hasil = DATA
    if sks is not None:
        hasil = [mk for mk in hasil if mk["sks"] == sks]
    return hasil[:batas]


@router.get("/{kode}")
def detail_matkul(kode: str):
    mk = cari(kode)
    if mk is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    return mk


@router.post("", status_code=201, dependencies=[Depends(wajib_kunci)])
def tambah_matkul(data: MatkulIn):
    if cari(data.kode) is not None:
        raise HTTPException(409, "Kode mata kuliah sudah ada")
    baru = data.model_dump()
    DATA.append(baru)
    return baru


@router.put("/{kode}", dependencies=[Depends(wajib_kunci)])
def ubah_matkul(kode: str, data: MatkulUbah):
    mk = cari(kode)
    if mk is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    mk.update(data.model_dump())
    return mk


@router.delete("/{kode}", status_code=204, dependencies=[Depends(wajib_kunci)])
def hapus_matkul(kode: str):
    mk = cari(kode)
    if mk is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    DATA.remove(mk)
    return Response(status_code=204)
