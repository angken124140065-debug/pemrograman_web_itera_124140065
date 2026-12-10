# REST API Inventaris Produk

## Identitas Praktikan
- **Nama:** Angken Muhatun Nufus
- **NIM:** 124140065
- **Pertemuan:** 7

## Deskripsi
Aplikasi ini merupakan backend REST API untuk mengelola data kategori dan produk menggunakan Pyramid Framework, PostgreSQL, SQLAlchemy ORM, Alembic, Marshmallow, dan pytest.

API CRUD Matakuliah dari praktikum sebelumnya tetap dipertahankan sebagai bagian dari pengembangan proyek.

## Relasi Model

Aplikasi memiliki dua model utama:

1. **Category** (`categories`): menyimpan `id`, `nama_kategori`, dan `deskripsi`.
2. **Product** (`products`): menyimpan `id`, `nama_produk`, `harga`, `stok`, dan `category_id`.

Kedua model memiliki relasi **one-to-many (1:N)**. Satu kategori dapat memiliki banyak produk, sedangkan setiap produk terhubung dengan satu kategori.

Relasi tersebut menggunakan `products.category_id` sebagai foreign key yang mengacu pada `categories.id`. Pada SQLAlchemy, relasi menggunakan `relationship()` dan `back_populates`.

## Teknologi yang Digunakan
- Python
- Pyramid Framework
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Marshmallow
- pytest
- WebTest

## Struktur Folder Utama

```text
pyramid_mahasiswa/
├── models/
│   ├── category.py
│   ├── product.py
│   ├── matakuliah.py
│   └── meta.py
├── schemas/
│   ├── category_schema.py
│   └── product_schema.py
├── services/
│   ├── category_service.py
│   └── product_service.py
├── alembic/
│   └── versions/
├── category_views.py
├── product_views.py
├── test_api.py
├── tests.py
├── routes.py
└── __init__.py
```

## Endpoint API

### 1. Category

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/categories` | Mengambil semua kategori |
| GET | `/api/categories/{id}` | Mengambil detail kategori |
| POST | `/api/categories` | Menambahkan kategori |
| PUT | `/api/categories/{id}` | Mengubah kategori |
| DELETE | `/api/categories/{id}` | Menghapus kategori |

Contoh body POST/PUT:

```json
{
  "nama_kategori": "Elektronik",
  "deskripsi": "Perangkat elektronik"
}
```

### 2. Product

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/products` | Mengambil semua produk |
| GET | `/api/products/{id}` | Mengambil detail produk |
| POST | `/api/products` | Menambahkan produk |
| PUT | `/api/products/{id}` | Mengubah produk |
| DELETE | `/api/products/{id}` | Menghapus produk |

Contoh body POST/PUT:

```json
{
  "nama_produk": "Mouse Wireless",
  "harga": "125000.00",
  "stok": 10,
  "category_id": 1
}
```

### 3. Matakuliah

Endpoint CRUD Matakuliah dari praktikum sebelumnya tetap dipertahankan pada:

- `/api/matakuliah`
- `/api/matakuliah/{id}`

## Validasi Marshmallow

Validasi input diterapkan menggunakan Marshmallow dengan ketentuan:

- Nama kategori wajib diisi, minimal 2 karakter dan maksimal 100 karakter.
- Nama produk wajib diisi, minimal 2 karakter dan maksimal 150 karakter.
- Harga harus berupa angka dan tidak boleh negatif.
- Stok harus berupa bilangan bulat dan tidak boleh negatif.
- `category_id` wajib berupa ID positif dan harus merujuk pada kategori yang tersedia.
- Data yang tidak memenuhi validasi akan menghasilkan respons HTTP 400.

## Instalasi dan Konfigurasi

Pastikan Python, PostgreSQL, dan Git sudah terpasang. Jalankan perintah berikut melalui PowerShell dari folder proyek.

### 1. Membuat Virtual Environment

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Menginstal Dependensi

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

### 3. Membuat Database PostgreSQL

Buat database dengan nama `pyramid_mahasiswa` melalui pgAdmin atau psql.

Sesuaikan nama database, username, dan password dengan konfigurasi PostgreSQL pada komputer masing-masing.

### 4. Mengatur File `.env`

Salin file `.env.example` menjadi `.env`, kemudian sesuaikan konfigurasi `DATABASE_URL`.

```env
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/pyramid_mahasiswa
```

Ganti `username` dan `password` sesuai konfigurasi PostgreSQL yang digunakan.

File `.env` tidak disertakan dalam GitHub karena berisi konfigurasi lokal dan informasi koneksi database. Jika file `.env` tidak tersedia, aplikasi menggunakan konfigurasi cadangan pada `development.ini`.

## Migrasi Database dengan Alembic

Migrasi digunakan untuk membuat dan memperbarui struktur tabel database.

Jalankan perintah berikut untuk menerapkan seluruh migrasi:

```powershell
alembic -c development.ini upgrade head
```

Untuk membuat revisi migrasi baru setelah melakukan perubahan model:

```powershell
alembic -c development.ini revision --autogenerate -m "deskripsi perubahan"
```

Kemudian terapkan migrasi:

```powershell
alembic -c development.ini upgrade head
```

## Menjalankan Server Pyramid

Jalankan perintah:

```powershell
pserve development.ini --reload
```

Server berjalan pada alamat:

`http://localhost:6543`

## Menjalankan Pengujian Otomatis

Pengujian dilakukan menggunakan pytest dengan perintah:

```powershell
pytest -v
```

Pengujian mencakup:
1. Pembuatan kategori.
2. Pembuatan produk yang terhubung dengan kategori.
3. Validasi stok produk yang tidak sesuai.
4. Pengujian bawaan Pyramid untuk kondisi berhasil.
5. Pengujian bawaan Pyramid untuk kondisi gagal.

**Hasil pengujian:** 5 passed, 3 warnings.

Peringatan yang muncul merupakan peringatan deprecation dari beberapa library dan tidak menyebabkan pengujian gagal.

## Git Ignore

File `.gitignore` digunakan untuk mengecualikan file dan folder yang tidak perlu diunggah ke GitHub, antara lain:

- `venv/`
- `.venv/`
- `.env`
- `__pycache__/`
- `.pytest_cache/`
- `node_modules/`

## Frontend React

Frontend React merupakan bagian bonus dari pengembangan aplikasi dan tidak disertakan dalam pengerjaan backend ini.
