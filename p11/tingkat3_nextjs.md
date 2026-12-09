# Tingkat 3: menyambungkan Next.js P7 ke API

Sisi API (CORS) sudah ada di `starter/main.py`. Yang tersisa adalah halaman Next.js P7.
Potongan di bawah adalah **contoh**; sesuaikan nama state, komponen, dan class CSS dengan kode P7-mu.

## Soal 3.1: ambil data dan kirim POST

Pakai `"use client"` karena halaman memakai state dan fetch dari browser.

```jsx
"use client";
import { useEffect, useState } from "react";

const API = "http://localhost:8000";

export default function Matkul() {
  const [daftar, setDaftar] = useState([]);
  const [form, setForm] = useState({ kode: "", nama: "", sks: "" });
  const [pesan, setPesan] = useState(null); // { jenis: "ok" | "galat", teks }

  async function muat() {
    const res = await fetch(`${API}/matkul`);
    setDaftar(await res.json());
  }

  useEffect(() => {
    muat();
  }, []);

  async function kirim(e) {
    e.preventDefault();
    const res = await fetch(`${API}/matkul`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...form, sks: Number(form.sks) }), // sks harus angka
    });
    const isi = await res.json();

    // Soal 3.2: pesan sesuai kode status
    if (res.status === 201) {
      setPesan({ jenis: "ok", teks: `Berhasil menambah ${isi.nama}` });
      setForm({ kode: "", nama: "", sks: "" });
      muat();
    } else if (res.status === 422) {
      // 422: detail adalah array, ambil pesan pertama
      setPesan({ jenis: "galat", teks: isi.detail[0].msg });
    } else {
      // 409 dan lainnya: detail berupa teks
      setPesan({ jenis: "galat", teks: isi.detail });
    }
  }

  return (
    <div>
      <form onSubmit={kirim}>
        <input placeholder="IF25-22014" value={form.kode}
               onChange={(e) => setForm({ ...form, kode: e.target.value })} />
        <input placeholder="Nama" value={form.nama}
               onChange={(e) => setForm({ ...form, nama: e.target.value })} />
        <input placeholder="SKS" value={form.sks}
               onChange={(e) => setForm({ ...form, sks: e.target.value })} />
        <button type="submit">Tambah</button>
        {pesan && <p style={{ color: pesan.jenis === "ok" ? "green" : "crimson" }}>{pesan.teks}</p>}
      </form>

      <ul>
        {daftar.map((m) => (
          <li key={m.kode}>{m.kode} - {m.nama} ({m.sks} SKS)</li>
        ))}
      </ul>
    </div>
  );
}
```

## Penjelasan singkat

- **CORS**: browser menolak halaman di `:3000` memanggil API di `:8000` kecuali API membalas header `Access-Control-Allow-Origin`. `CORSMiddleware` di `main.py` yang menambahkannya.
- **`detail[0].msg`**: untuk 422 FastAPI membalas `{"detail": [{"loc": [...], "msg": "...", "type": "..."}]}`, jadi `detail` itu array. Untuk 404 dan 409, `detail` berupa teks biasa. Itu sebabnya ada percabangan `if` di atas.
- **`Number(form.sks)`**: input HTML selalu menghasilkan string. Tanpa konversi, FastAPI akan menolak dengan 422 padahal isinya sudah benar.

## Untuk Pengayaan (versi `pengayaan/`)

POST, PUT, dan DELETE wajib header `X-Kunci`. Tambahkan di `headers` fetch:

```js
headers: { "Content-Type": "application/json", "X-Kunci": "rahasia-124140155" },
```
