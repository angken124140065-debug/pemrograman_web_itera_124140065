# REST API Inventaris Produk

## Identitas Praktikan
- **Nama:** Angken Muhatun Nufus
- **NIM:** 124140065
- **Pertemuan:** 7

## Deskripsi
Aplikasi backend REST API untuk mengelola kategori dan produk menggunakan Pyramid Framework, PostgreSQL, SQLAlchemy ORM, Alembic, Marshmallow, dan pytest. API CRUD Matakuliah dari praktikum sebelumnya tetap dipertahankan.

## Relasi Model
Aplikasi memiliki dua model utama:

1. **Category** (`categories`): menyimpan `id`, `nama_kategori`, dan `deskripsi`.
2. **Product** (`products`): menyimpan `id`, `nama_produk`, `harga`, `stok`, dan `category_id`.

Relasinya adalah **one-to-many (1:N)**. Satu kategori dapat memiliki banyak produk. Setiap produk terhubung ke satu kategori melalui `products.category_id` sebagai foreign key yang mengacu ke `categories.id`. Relasi SQLAlchemy menggunakan `relationship()` dan `back_populates`.

## Teknologi
- Python dan Pyramid Framework
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Marshmallow
- pytest dan WebTest

## Struktur Folder Utama
```text
pyramid_mahasiswa/
├── models/
│   ├── category.py
│   ├── product.py
│   └── matakuliah.py
├── schemas/
│   ├── category_schema.py
│   └── product_schema.py
├── services/
│   ├── category_service.py
│   └── product_service.py
├── views/
│   ├── category_views.py
│   ├── product_views.py
│   └── matakuliah.py
├── alembic/
│   └── versions/
├── test_api.py
└── routes.py
```

## Endpoint API

### Category
| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/categories` | Mengambil semua kategori |
| GET | `/api/categories/{id}` | Mengambil detail kategori |
| POST | `/api/categories` | Menambah kategori |
| PUT | `/api/categories/{id}` | Mengubah kategori |
| DELETE | `/api/categories/{id}` | Menghapus kategori |

Contoh body POST/PUT:
```json
{
  "nama_kategori": "Elektronik",
  "deskripsi": "Perangkat elektronik"
}
```

### Product
| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/products` | Mengambil semua produk |
| GET | `/api/products/{id}` | Mengambil detail produk |
| POST | `/api/products` | Menambah produk |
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

## Validasi Marshmallow
- Nama kategori minimal 2 karakter dan maksimal 100 karakter.
- Nama produk minimal 2 karakter dan maksimal 150 karakter.
- Harga harus berupa angka dan tidak boleh negatif.
- Stok harus bilangan bulat dan tidak boleh negatif.
- `category_id` wajib berupa ID positif dan harus merujuk kategori yang tersedia.
- Field wajib yang tidak dikirim atau tidak valid akan menghasilkan respons HTTP 400.

## Instalasi dan Konfigurasi

Pastikan Python, PostgreSQL, dan Git sudah terpasang. Jalankan perintah dari folder proyek.

### 1. Buat dan aktifkan virtual environment (PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Instal dependensi
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

### 3. Buat database PostgreSQL
Buat database bernama `pyramid_mahasiswa` melalui pgAdmin atau psql. Sesuaikan nama database, username, dan password dengan konfigurasi lokal.

### 4. Konfigurasi `.env`
Salin `.env.example` menjadi `.env`, lalu sesuaikan `DATABASE_URL`:
```env
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/pyramid_mahasiswa
```
File `.env` tidak diunggah ke GitHub karena berisi konfigurasi lokal. Jika `.env` tidak tersedia, aplikasi menggunakan URL cadangan di `development.ini`.

## Migrasi Database Alembic
Migrasi awal Pertemuan 6 membuat tabel Matakuliah. Migrasi berikutnya menambahkan tabel Category dan Product.

```powershell
alembic -c development.ini upgrade head
```

Untuk membuat revisi migrasi baru setelah mengubah model:
```powershell
alembic -c development.ini revision --autogenerate -m "deskripsi perubahan"
alembic -c development.ini upgrade head
```

## Menjalankan Server Pyramid
```powershell
pserve development.ini --reload
```
Server berjalan pada `http://localhost:6543`.

## Menjalankan Unit Test
```powershell
pytest -v
```
Pengujian pada `pyramid_mahasiswa/test_api.py` mencakup pembuatan kategori, pembuatan produk dengan kategori, dan validasi stok produk.

## .gitignore
Folder/file berikut diabaikan dari Git:
- `venv/`, `.venv/`
- `.env`
- `__pycache__/`
- `.pytest_cache/`
- `node_modules/`

## Frontend React
Frontend React merupakan bagian bonus dan tidak disertakan pada pengerjaan backend ini.
