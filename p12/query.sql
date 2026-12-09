-- query.sql: semua query hands-on P12 (NIM 124140155, A = 5, B = 5)

-- ===== Tingkat 1, Soal 1.1: tambah diri sendiri =====
INSERT INTO mahasiswa (nim, nama) VALUES ('124140155', 'Qinthafa Treza Aimar');

-- 3 + (A mod 3) = 3 + (5 mod 3) = 5 mata kuliah, semester 3.
-- id mahasiswa diambil lewat subquery supaya tidak perlu hafal angkanya.
INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '124140155'), 1, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140155'), 2, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140155'), 3, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140155'), 4, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140155'), 5, 3);

SELECT * FROM mahasiswa;
SELECT * FROM krs WHERE mahasiswa_id = (SELECT id FROM mahasiswa WHERE nim = '124140155');

-- ===== Soal 1.2: SKS 3 urut nama, lalu UPDATE satu baris =====
-- sebelum
SELECT kode, nama, sks FROM matkul WHERE sks = 3 ORDER BY nama;

UPDATE matkul SET sks = 4 WHERE kode = 'IF25-21020';  -- WHERE: hanya Jaringan Komputer

-- sesudah
SELECT kode, nama, sks FROM matkul ORDER BY nama;

-- ===== Tingkat 2, Soal 2.1: KRS lengkap semester 3 (JOIN tiga tabel) =====
SELECT m.nama AS mahasiswa, k.nama AS mata_kuliah, k.sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY m.nama, k.nama;

-- ===== Soal 2.2: total SKS per mahasiswa, hanya yang di atas 6 + B = 11 =====
SELECT m.nama, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
GROUP BY m.id, m.nama
HAVING SUM(k.sks) > 11;

-- Versi Tugas Minggu 12 (batas tetap 6):
SELECT m.nama, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
GROUP BY m.id, m.nama
HAVING SUM(k.sks) > 6
ORDER BY total_sks DESC;
