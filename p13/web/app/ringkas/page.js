"use client";
import { useRef, useState } from "react";

const API_URL = "http://localhost:8000";
const KATEGORI = ["akademik", "kemahasiswaan", "beasiswa", "keuangan", "lainnya"];

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [detik, setDetik] = useState(0);
  const [hasil, setHasil] = useState(null); // { poin: [...], kategori }
  const [galat, setGalat] = useState("");
  const pengendali = useRef(null); // AbortController permintaan yang sedang jalan
  const pewaktu = useRef(null);

  function selesai() {
    clearInterval(pewaktu.current);
    setMemuat(false);
    pengendali.current = null;
  }

  async function ringkas() {
    setGalat("");
    setHasil(null);
    setMemuat(true);
    setDetik(0);
    pewaktu.current = setInterval(() => setDetik((d) => d + 1), 1000);
    pengendali.current = new AbortController();

    try {
      const res = await fetch(`${API_URL}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: pengendali.current.signal,
      });
      if (res.status === 422) {
        setGalat("Teks terlalu pendek atau terlalu panjang (50 sampai 4500 karakter).");
      } else if (res.status === 502) {
        setGalat("Model AI gagal memberi ringkasan yang valid. Coba lagi sebentar lagi.");
      } else if (!res.ok) {
        setGalat(`Server menjawab dengan kode ${res.status}.`);
      } else {
        setHasil(await res.json());
      }
    } catch (err) {
      if (err.name === "AbortError") setGalat("Permintaan dibatalkan.");
      else setGalat("Tidak bisa terhubung ke server. Pastikan FastAPI sudah menyala.");
    } finally {
      selesai();
    }
  }

  function batalkan() {
    pengendali.current?.abort();
  }

  function ubahPoin(i, nilai) {
    setHasil({ ...hasil, poin: hasil.poin.map((p, j) => (j === i ? nilai : p)) });
  }

  return (
    <main>
      <h1>Ringkas pengumuman</h1>

      <label htmlFor="teks">Teks pengumuman</label>
      <textarea
        id="teks"
        rows={8}
        style={{ width: "100%", display: "block", margin: "0.5rem 0" }}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        placeholder="Tempel pengumuman ITERA di sini (minimal 50 karakter)"
      />
      <p style={{ fontSize: "0.85rem", color: "#555" }}>{teks.length} / 4500 karakter</p>

      <button type="button" onClick={ringkas} disabled={memuat || teks.trim() === ""}>
        {memuat ? "Meringkas..." : "Ringkas"}
      </button>{" "}
      {memuat && (
        <button type="button" onClick={batalkan}>
          Batalkan
        </button>
      )}

      {memuat && (
        <p role="status">
          Sedang meringkas, biasanya 5 sampai 20 detik... ({detik} detik)
        </p>
      )}

      {galat && (
        <p role="alert" style={{ color: "#b91c1c" }}>
          {galat}
        </p>
      )}

      {hasil && (
        <section style={{ marginTop: "1.5rem", border: "1px solid #ccc", borderRadius: 8, padding: "1rem" }}>
          <p>
            <strong style={{ background: "#fde68a", padding: "2px 8px", borderRadius: 4 }}>Dibuat AI</strong>{" "}
            <small>Periksa dan sunting sebelum dipakai, AI bisa keliru.</small>
          </p>

          <label htmlFor="kategori">Kategori</label>{" "}
          <select
            id="kategori"
            value={hasil.kategori}
            onChange={(e) => setHasil({ ...hasil, kategori: e.target.value })}
          >
            {KATEGORI.map((k) => (
              <option key={k}>{k}</option>
            ))}
          </select>

          <p>Poin ringkasan:</p>
          {hasil.poin.map((p, i) => (
            <textarea
              key={i}
              aria-label={`Poin ${i + 1}`}
              rows={2}
              style={{ width: "100%", display: "block", marginBottom: "0.5rem" }}
              value={p}
              onChange={(e) => ubahPoin(i, e.target.value)}
            />
          ))}
        </section>
      )}
    </main>
  );
}
