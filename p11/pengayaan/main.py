"""Hands-on P11 Pengayaan: endpoint dipindah ke routers/matkul.py."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import matkul

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],  # termasuk X-Kunci dari halaman Next.js
)

app.include_router(matkul.router)


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}
