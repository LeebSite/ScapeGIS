# 🗺️ ScapeGIS - SaaS WebGIS Platform (Monorepo)
[![CI](https://github.com/LeebSite/ScapeGIS/actions/workflows/ci.yml/badge.svg)](https://github.com/LeebSite/ScapeGIS/actions/workflows/ci.yml)

Monorepo resmi untuk **ScapeGIS**, platform SaaS WebGIS modern yang menggabungkan engine pengolahan data spasial berkinerja tinggi (FastAPI + PostGIS) dengan antarmuka peta interaktif multi-role (Next.js 14 + MapLibre GL).

---

## 🏗️ Arsitektur Monorepo

```text
ScapeGIS/
├── backend/                  # Fast API (Python 3.12) Service
│   ├── alembic/              # Database Migrations (PostGIS)
│   ├── app/                  # Application Core, Models, Services & Routers
│   │   ├── api/              # REST API Endpoints v1
│   │   ├── core/             # Engine GIS (gis_processor.py), Security, RBAC, Rate Limiting
│   │   ├── db/               # SQLAlchemy Models (User, Role, GISDataset, GISLayer, GISFeature)
│   │   ├── repositories/     # Data Access Layer
│   │   ├── schemas/          # Pydantic Schemas
│   │   └── services/         # Business Logic Layer
│   ├── storage/              # Local GIS File Storage (raw & temp extraction)
│   ├── requirements.txt      # Python Dependencies
│   └── .env                  # Backend Environment Config
│
├── frontend/                 # Next.js 14 (App Router + TypeScript) Application
│   ├── app/                  # Multi-Role Dashboard (Admin & Developer), Auth, Map Viewers
│   ├── components/           # UI Components (GIS Maps, Layer Selectors, UI Primitives)
│   ├── lib/                  # API Services (Axios), Custom Hooks, Types & Mocks
│   ├── docs/                 # Documentation (GIS Features & Map Comparisons)
│   ├── package.json          # Frontend Dependencies
│   └── .env.local            # Frontend Environment Config
│
└── README.md                 # Dokumentasi Utama Monorepo
```

---

## ⚙️ Ringkasan Fitur & Teknologi

### 🐍 Backend (`/backend`)
- **Tech Stack**: FastAPI (Python 3.12), PostgreSQL + PostGIS, GeoPandas, Shapely, PyProj, Fiona, SQLAlchemy 2.0, Alembic.
- **Autentikasi & Otorisasi**: OAuth2 (Google/GitHub/MS), Magic Link Email, OTP Login, RBAC (Role-Based Access Control), Session Revocation, Rate Limiting, Audit Trail Logging.
- **GIS Engine**:
  - Multi-Format Support: Shapefile (`.shp`), GeoJSON (`.geojson`), GeoPackage (`.gpkg`), KML (`.kml`), dan ZIP multi-layer.
  - Automatic Reprojection (CRS): Konversi otomatis CRS lokal/UTM ke `EPSG:4326` (WGS84).
  - Spatial Bounding Box: Perhitungan otomatis `[minx, miny, maxx, maxy]` untuk auto-fit zoom di frontend.
  - GeoJSON API: Endpoint siap pakai untuk rendering layer di frontend Leaflet / MapLibre.

### ⚛️ Frontend (`/frontend`)
- **Tech Stack**: Next.js 14 (App Router), TypeScript, Tailwind CSS, Shadcn UI, MapLibre GL, React-Leaflet.
- **Multi-Role Dashboards**: Pemisahan antarmuka antara Admin (`/dashboard/admin`) dan Developer/Client (`/dashboard/developer`).
- **Engine Peta**: OpenStreetMap Tiles gratis berbasis MapLibre GL (dengan opsi Vector Tiles Mapbox Premium). Solusi SSR-safe client components.
- **Manajemen Workspace & Tim**: Undangan anggota tim via email ber-token (`/invitations/[token]`) & manajemen langganan (Free, Pro, Enterprise).

---

## 🚀 Panduan Memulai (Quickstart)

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
Backend API akan berjalan di: `http://localhost:8000` (Dokumentasi Swagger OpenAPI di `http://localhost:8000/docs`).

### 2. Menjalankan Frontend Next.js

```bash
cd frontend
npm install
npm run dev
```
Frontend akan berjalan di: `http://localhost:3000`.

---

## 📝 Konvensional Commit & Kontribusi

Proyek ini menggunakan **Conventional Commits** standar:
- `feat(monorepo): ...` untuk fitur monorepo
- `feat(gis): ...` untuk fitur engine GIS / peta
- `feat(auth): ...` untuk fitur autentikasi & pengguna
- `fix(fe): ...` atau `fix(be): ...` untuk perbaikan bug
