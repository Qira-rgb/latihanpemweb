"""Dependency: penjaga kunci untuk endpoint yang mengubah data."""
import secrets

from fastapi import Header, HTTPException

KUNCI = "rahasia-124140155"  # format soal: rahasia-NIM


def wajib_kunci(x_kunci: str | None = Header(default=None)):
    """Menolak dengan 401 bila header X-Kunci tidak ada atau salah.

    FastAPI mengubah nama parameter x_kunci menjadi header "X-Kunci".
    """
    if x_kunci is None or not secrets.compare_digest(x_kunci, KUNCI):
        raise HTTPException(status_code=401, detail="Kunci salah atau tidak ada")
