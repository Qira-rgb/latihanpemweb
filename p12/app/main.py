from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulUbah(BaseModel):
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


class MatkulIn(MatkulUbah):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")


class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


def cari(db, kode):
    return db.scalars(select(Matkul).where(Matkul.kode == kode)).first()


@app.get("/matkul", response_model=list[MatkulOut])
def daftar(sks: int | None = None, db: Session = Depends(get_db)):
    perintah = select(Matkul).order_by(Matkul.kode)
    if sks is not None:
        perintah = perintah.where(Matkul.sks == sks)
    return db.scalars(perintah).all()


@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail(kode: str, db: Session = Depends(get_db)):
    mk = cari(db, kode)
    if mk is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    return mk


@app.post("/matkul", status_code=201, response_model=MatkulOut)
def tambah(data: MatkulIn, db: Session = Depends(get_db)):
    if cari(db, data.kode):
        raise HTTPException(409, "Kode mata kuliah sudah ada")
    mk = Matkul(**data.model_dump())
    db.add(mk)
    db.commit()
    db.refresh(mk)
    return mk


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah(kode: str, data: MatkulUbah, db: Session = Depends(get_db)):
    mk = cari(db, kode)
    if mk is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    for kolom, nilai in data.model_dump().items():
        setattr(mk, kolom, nilai)
    db.commit()
    db.refresh(mk)
    return mk


@app.delete("/matkul/{kode}", status_code=204)
def hapus(kode: str, db: Session = Depends(get_db)):
    mk = cari(db, kode)
    if mk is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    db.delete(mk)
    db.commit()
    return Response(status_code=204)