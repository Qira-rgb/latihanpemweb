from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    print("Mata kuliah 3 SKS (urut nama):")
    for mk in db.scalars(select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)):
        print(" ", mk.kode, mk.nama, mk.sks)

    ada = db.scalars(select(Matkul).where(Matkul.kode == "IF25-22030")).first()
    if ada is None:
        db.add(Matkul(kode="IF25-22030", nama="Kecerdasan Buatan", sks=3))
        db.commit()
        print("Ditambahkan: Kecerdasan Buatan")
    else:
        print("Sudah ada di database:", ada.nama)