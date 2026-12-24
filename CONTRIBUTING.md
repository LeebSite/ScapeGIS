# Berkontribusi ke ScapeGIS

Terima kasih sudah mau membantu. Panduan ini singkat saja supaya kontribusi pertama tidak tersesat.

## Menyiapkan lingkungan

Ikuti bagian Menjalankan secara lokal di [README.md](README.md). Kamu membutuhkan Python 3.12, Node.js, dan PostgreSQL dengan ekstensi PostGIS. Isi berkas environment dari contoh yang tersedia dengan kredensial milik sendiri, jangan pernah commit berkas `.env` atau data berisi token.

## Sebelum membuka pull request

- Jalankan test backend: `cd backend` lalu `pytest tests -q`.
- Jalankan build frontend: `cd frontend` lalu `npm run build`.
- Pastikan CI hijau. Job backend memakai service PostGIS di GitHub Actions, jadi kegagalan yang hanya muncul di CI biasanya soal migrasi atau data awal.
- Satu pull request untuk satu perubahan yang jelas. Perbaikan bug dan fitur baru jangan dicampur.

## Gaya commit

Proyek ini memakai Conventional Commits berbahasa Indonesia:

- `feat(gis): ...` untuk fitur engine GIS atau peta
- `feat(auth): ...` untuk autentikasi dan pengguna
- `feat(monorepo): ...` untuk perubahan lintas backend dan frontend
- `fix(be): ...` atau `fix(fe): ...` untuk perbaikan bug
- `docs: ...` untuk dokumentasi

## Melaporkan bug

Buka issue dengan langkah reproduksi, hasil yang diharapkan, hasil yang terjadi, dan format berkas GIS yang dipakai bila bug-nya soal unggahan atau tampilan layer. Jangan lampirkan berkas data yang berisi informasi pribadi atau rahasia.

## Hal yang perlu dijaga

- Geometri selalu disimpan dalam EPSG:4326, reproyeksi dilakukan saat berkas masuk.
- Akses data selalu dibatasi workspace dan peran pengguna di backend.
- Jangan menambah dependensi baru tanpa alasan yang ditulis di pull request.
