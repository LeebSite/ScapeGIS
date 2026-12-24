# ScapeGIS

[![CI](https://github.com/LeebSite/ScapeGIS/actions/workflows/ci.yml/badge.svg)](https://github.com/LeebSite/ScapeGIS/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/LeebSite/ScapeGIS)](https://github.com/LeebSite/ScapeGIS/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Data spasial untuk pengembangan properti biasanya tersebar di berkas Shapefile, GeoJSON, dan spreadsheet yang sulit dibagikan ke tim. ScapeGIS adalah platform WebGIS yang mengunggah berkas GIS, mengolahnya di server, lalu menampilkannya sebagai peta interaktif yang bisa diakses beberapa peran pengguna dalam satu workspace.

Backend-nya memakai FastAPI dan PostGIS sebagai mesin spasial, frontend-nya Next.js 14 dan MapLibre GL. Data contoh yang pernah diolah platform ini mencakup 20 layer dengan 23.335 fitur untuk wilayah Pekanbaru.

## Fitur utama

- Unggah berkas GIS multi-format: Shapefile (`.shp`), GeoJSON (`.geojson`), GeoPackage (`.gpkg`), KML (`.kml`), dan ZIP berisi beberapa layer.
- Reproyeksi otomatis dari CRS lokal atau UTM ke EPSG:4326 (WGS84) supaya semua layer tampil selaras di peta web.
- Perhitungan bounding box otomatis untuk auto-fit zoom saat layer dibuka.
- Endpoint GeoJSON siap pakai untuk rendering layer di MapLibre GL dan Leaflet.
- Workspace multitenant dengan undangan anggota tim lewat email ber-token dan paket langganan Free, Pro, dan Enterprise.
- Dashboard terpisah untuk Admin dan Developer atau Client.
- Autentikasi OAuth2 (Google, GitHub, Microsoft), magic link email, dan OTP, dilengkapi RBAC, pencabutan sesi, rate limiting, dan audit trail.

## Arsitektur

ScapeGIS adalah monorepo dengan dua aplikasi yang berjalan terpisah dan berkomunikasi lewat REST API.

- Backend FastAPI (Python 3.12) menangani autentikasi, otorisasi, unggahan berkas, dan pengolahan spasial. GeoPandas, Shapely, PyProj, dan Fiona dipakai untuk membaca dan mentransformasi data GIS, SQLAlchemy 2.0 dan Alembic untuk akses data dan migrasi, PostgreSQL dengan ekstensi PostGIS untuk penyimpanan geometri.
- Frontend Next.js 14 (App Router, TypeScript) menampilkan dashboard multi-peran dan peta interaktif berbasis MapLibre GL dengan tile OpenStreetMap, dibantu Tailwind CSS dan shadcn/ui.

## Menjalankan secara lokal

Prasyarat: Python 3.12, Node.js, dan PostgreSQL dengan ekstensi PostGIS yang sudah berjalan. Siapkan berkas environment backend dan frontend dari contoh yang tersedia di masing-masing folder, isi kredensial database dan OAuth milik sendiri, jangan memakai nilai contoh untuk lingkungan bersama.

### 1. Menjalankan Backend FastAPI

```bash
cd backend
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/macOS:
# source venv/bin/activate

pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

Backend API akan berjalan di `http://localhost:8000`, dokumentasi Swagger OpenAPI di `http://localhost:8000/docs`.

### 2. Menjalankan Frontend Next.js

```bash
cd frontend
npm install
npm run dev
```

Frontend akan berjalan di `http://localhost:3000`.

## Menjalankan test dan build

Test backend memakai pytest dan membutuhkan database PostGIS yang bisa diakses dari konfigurasi test:

```bash
cd backend
pytest tests -q
```

Build frontend untuk memastikan tidak ada error TypeScript dan ESLint:

```bash
cd frontend
npm run build
```

Keduanya juga dijalankan otomatis oleh GitHub Actions pada setiap push ke `main`, dengan service PostGIS khusus untuk job backend.

## Struktur folder

```text
ScapeGIS/
├── backend/                  # FastAPI (Python 3.12)
│   ├── alembic/              # Migrasi database PostGIS
│   ├── app/
│   │   ├── api/              # Endpoint REST API v1
│   │   ├── core/             # Engine GIS, keamanan, RBAC, rate limiting
│   │   ├── db/               # Model SQLAlchemy
│   │   ├── repositories/     # Lapisan akses data
│   │   ├── schemas/          # Skema Pydantic
│   │   └── services/         # Logika bisnis
│   ├── storage/              # Penyimpanan berkas GIS lokal
│   └── requirements.txt
├── frontend/                 # Next.js 14 (App Router, TypeScript)
│   ├── app/                  # Dashboard multi-peran, auth, penampil peta
│   ├── components/           # Komponen UI dan peta
│   ├── lib/                  # Layanan API, hooks, tipe data
│   └── package.json
└── README.md
```

## Keputusan teknis

- **PostGIS sebagai penyimpanan geometri.** Query spasial seperti nearest feature dan containment dijalankan di database, bukan di memori aplikasi, supaya tetap masuk akal saat jumlah fitur membesar.
- **Semua geometri disimpan dalam EPSG:4326.** Berkas yang diunggah boleh memakai CRS apa pun, tetapi direproyeksi saat masuk. Frontend tidak perlu menebak sistem koordinat tiap layer.
- **Workspace multitenant.** Dataset, layer, dan anggota tim terikat ke workspace, sehingga data satu tim tidak tercampur dengan tim lain dan undangan anggota bisa dibatasi per workspace.
- **RBAC di backend, bukan hanya di tampilan.** Peran Admin dan Developer dibedakan di API, jadi menyembunyikan menu di frontend bukan satu-satunya pengaman.

## Batasan

ScapeGIS saat ini adalah platform demo dan portofolio, bukan layanan berbayar, dan belum memiliki pelanggan. Fitur Spatial AI masih berada di branch pengembangan terpisah dan belum di-merge ke `main`, jadi belum termasuk rilis v1.0.0. Menjalankannya secara lokal membutuhkan PostgreSQL dengan PostGIS dan kredensial OAuth sendiri.

## Kontribusi

Panduan singkat ada di [CONTRIBUTING.md](CONTRIBUTING.md). Proyek ini memakai Conventional Commits berbahasa Indonesia, contohnya `feat(gis): tambah endpoint bounding box` dan `fix(be): perbaiki reproyeksi layer UTM`.

## Lisensi

MIT, lihat [LICENSE](LICENSE).
