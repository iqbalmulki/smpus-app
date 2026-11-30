# 🏥 Schedule Management App — Puskesmas Sangkali

Aplikasi manajemen jadwal kegiatan Puskesmas Sangkali berbasis **Django REST Framework** (backend API) dan **Streamlit** (frontend interaktif).

---

## 📋 Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Teknologi](#teknologi)
- [Struktur Proyek](#struktur-proyek)
- [Instalasi & Setup](#instalasi--setup)
- [Menjalankan Aplikasi](#menjalankan-aplikasi)
- [API Endpoints](#api-endpoints)
- [Deployment](#deployment)

---

## ✨ Fitur Utama

- 📅 **Manajemen Jadwal** – Input, edit, hapus, dan tampilkan jadwal kegiatan harian puskesmas
- 🔀 **Randomize Jadwal** – Generate jadwal otomatis (dalam gedung, luar gedung BOK, luar gedung lainnya)
- 🔗 **Sinkronisasi Google Sheets** – Import data jadwal langsung dari Google Spreadsheet
- 🏖️ **Hari Libur Nasional** – Sinkronisasi otomatis hari libur nasional & cuti bersama via API Nager.Date
- 📄 **Export PDF** – Cetak jadwal bulanan ke format PDF (ReportLab)
- 🔐 **Autentikasi** – Login/logout berbasis Token Authentication (DRF)
- 🌐 **CORS Support** – Siap diintegrasikan dengan frontend Vercel / deployment cloud

---

## 🛠️ Teknologi

| Layer      | Teknologi                                      |
|------------|------------------------------------------------|
| Backend    | Django 5.x + Django REST Framework            |
| Frontend   | Streamlit                                      |
| Database   | SQLite (dev) / PostgreSQL via `DATABASE_URL` (prod) |
| PDF        | ReportLab                                      |
| Auth       | DRF Token Authentication                       |
| Deployment | Railway (backend) + Vercel (frontend/opsional) |

---

## 📁 Struktur Proyek

```
schedule-manajemen-app/
├── manage.py                 # Django CLI entry point
├── frontend.py               # Streamlit frontend (all-in-one)
├── requirements.txt          # Python dependencies
├── Procfile                  # Konfigurasi deploy Railway/Heroku
├── db.sqlite3                # Database SQLite (development)
├── assets/
│   └── logo.png              # Logo Puskesmas
├── kegiatan/                 # Django app utama
│   ├── models.py             # Model: Kegiatan, HariLibur
│   ├── views.py              # API views & business logic
│   ├── urls.py               # URL routing API
│   ├── serializers.py        # DRF Serializers
│   ├── utils.py              # Utility functions
│   ├── constants.py          # Konstanta (daftar nama, lokasi, dll)
│   └── randomize_logic.py    # Logika generate jadwal otomatis
└── puskesmas/                # Konfigurasi proyek Django
    ├── settings.py
    ├── urls.py
    ├── wsgi.py
    └── asgi.py
```

---

## ⚙️ Instalasi & Setup

### Prasyarat

- Python 3.10+
- pip

### 1. Clone & Masuk ke Direktori

```bash
git clone <repo-url>
cd schedule-manajemen-app
```

### 2. Buat & Aktifkan Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Migrasi Database

```bash
python manage.py migrate
```

### 5. Buat Superuser (Opsional)

```bash
python manage.py createsuperuser
```

---

## 🚀 Menjalankan Aplikasi

Aplikasi ini terdiri dari **dua komponen** yang dijalankan secara terpisah:

### Backend (Django API) — Port 8000

```bash
python manage.py runserver
```

API tersedia di: `http://127.0.0.1:8000/api/`  
Admin panel: `http://127.0.0.1:8000/admin/`

### Frontend (Streamlit) — Port 8501

Buka terminal baru, lalu:

```bash
streamlit run frontend.py
```

Frontend tersedia di: `http://localhost:8501`

---

## 🔌 API Endpoints

Base URL: `/api/`

| Method   | Endpoint                             | Deskripsi                              | Auth    |
|----------|--------------------------------------|----------------------------------------|---------|
| `POST`   | `login/`                             | Login, mendapatkan token               | ✗ Publik |
| `POST`   | `logout/`                            | Logout, menghapus token                | ✓ Token  |
| `GET`    | `verify-token/`                      | Verifikasi token aktif                 | ✓ Token  |
| `GET/POST` | `kegiatan/`                        | List & tambah kegiatan                 | ✓ Token  |
| `GET/PUT/DELETE` | `kegiatan/<id>/`             | Detail, edit, hapus kegiatan           | ✓ Token  |
| `GET`    | `search-admin/`                      | Cari kegiatan (view admin)             | ✓ Token  |
| `GET`    | `search-user/`                       | Cari kegiatan (view user)              | ✓ Token  |
| `GET`    | `jadwal-terdekat/`                   | Jadwal kegiatan terdekat               | ✓ Token  |
| `POST`   | `sync-sheets/`                       | Sinkronisasi dari Google Sheets        | ✓ Token  |
| `POST`   | `delete-by-date/`                    | Hapus kegiatan berdasarkan tanggal     | ✓ Token  |
| `POST`   | `randomize-dalam-gedung/`            | Randomize jadwal dalam gedung          | ✓ Token  |
| `POST`   | `randomize-luar-gedung-bok/`         | Randomize jadwal luar gedung (BOK)     | ✓ Token  |
| `POST`   | `randomize-luar-gedung-lainnya/`     | Randomize jadwal luar gedung lainnya   | ✓ Token  |
| `POST`   | `simpan-jadwal-with-edit/`           | Simpan jadwal hasil randomize + edit   | ✓ Token  |
| `GET/POST` | `hari-libur/`                      | List & tambah hari libur               | ✓ Token  |
| `GET/PUT/DELETE` | `hari-libur/<id>/`           | Detail, edit, hapus hari libur         | ✓ Token  |
| `GET`    | `hari-libur-tahun/<tahun>/`          | Hari libur per tahun                   | ✓ Token  |
| `POST`   | `sync-hari-libur-api/`               | Sync hari libur dari Nager.Date API    | ✓ Token  |
| `POST`   | `sync-hari-libur-range/`             | Sync hari libur rentang tahun          | ✓ Token  |
| `POST`   | `auto-sync-hari-libur-tahun-depan/`  | Auto sync hari libur tahun depan       | ✓ Token  |

---

## ☁️ Deployment

### Railway (Backend)

Sudah dikonfigurasi via `Procfile`:
```
web: gunicorn puskesmas.wsgi --log-file -
```

Set environment variables di Railway:
```
DJANGO_SECRET_KEY=<secret-key-anda>
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=<domain-railway-anda>
DATABASE_URL=<postgresql-url>
```

### Vercel (Frontend Streamlit — opsional)

Streamlit dapat di-deploy ke Vercel atau platform lain yang mendukung Python. Pastikan variabel `API_BASE_URL` di `frontend.py` mengarah ke domain Railway.

---

## 📝 Catatan

- Database default adalah **SQLite** untuk development. Di production, set `DATABASE_URL` ke PostgreSQL.
- Google Sheets sync memerlukan file credentials Google OAuth (`credentials.json`).
- Hari libur nasional di-sync otomatis via [Nager.Date API](https://date.nager.at/) untuk Indonesia.

---

> Dibuat untuk kebutuhan manajemen jadwal kegiatan **Puskesmas Sangkali** 🏥
