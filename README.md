# ddp1-kelompok-14

Aplikasi web untuk saling bantu antar mahasiswa di lingkungan kampus. Proyek akhir mata kuliah Dasar-Dasar Pemrograman kelompok 14.

> **Status:** tahap perencanaan. Dokumen ini adalah panduan struktur program untuk seluruh anggota tim. Kalau ada keputusan yang berubah, **update dokumen ini** supaya tetap jadi acuan.

---

## 1. Ide singkat

(name_placeholder) punya tiga fitur:

| Fitur | Tujuan |
|---|---|
| **Titip & Pinjam** | Minta atau tawarkan pinjaman barang (charger, kalkulator, payung, dll.) |
| **Jastip** | Titip beli ke kantin atau tempat print, dengan upah yang jelas |
| **Mading Kilat** | Postingan berbatas waktu: sisa dagangan kantin yang mau tutup, tawaran jasa, barang hilang atau ketemu. Postingan hilang sendiri saat waktunya habis |

Kontak antar pengguna **tidak pakai fitur chat sendiri**. Tombol "Hubungi" membuka WhatsApp (`wa.me/<nomor>`) milik pemilik postingan.

---

## 2. Teknologi (Rancangan awal)

- **Python 3** + **Django** (kerangka web)
- **Django ORM** + **SQLite** (database bawaan, satu file `db.sqlite3`)
- **Django Template Language** (template HTML bawaan Django)
- **Django Auth** (sistem login, hash password, dan session sudah bawaan)
- **CSS + sedikit JavaScript** (tanpa framework frontend)
- Opsional kalau sempat: **htmx** untuk tombol aksi tanpa reload halaman

Alasan: Django sudah menyediakan login, form, validasi, proteksi keamanan dasar, dan halaman admin, jadi kita tidak perlu menulis semuanya dari nol.

---

## 3. Struktur folder (rencana)

Proyek Django dibagi jadi beberapa **app**. Satu fitur = satu app.

```
(name_placeholder)/                  # root repo
├── manage.py
├── config/                # pengaturan proyek
│   ├── settings.py
│   ├── urls.py            # daftar alamat utama (menyambung ke urls tiap app)
│   └── wsgi.py
├── core/                  # bagian bersama
│   ├── models.py          # model Post (dipakai tiga fitur)
│   └── migrations/
├── akun/                  # login, daftar, keluar, halaman /saya
│   ├── models.py          # model User (menambah kolom wa)
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── templates/akun/    # masuk.html, daftar.html, saya.html
├── mading/                # fitur Mading Kilat
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── templates/mading/  # daftar.html, baru.html, detail.html
├── pinjam/                # fitur Titip & Pinjam (struktur sama dengan mading)
├── jastip/                # fitur Jastip (struktur sama dengan mading)
├── templates/
│   └── base.html          # kerangka umum: navbar, tab, footer
├── static/
│   ├── style.css          # gaya umum (warna, kartu, chip, tab)
│   └── app.js             # countdown Mading dan interaksi kecil
├── requirements.txt
├── .gitignore
└── README.md
```

**Aturan folder:** tiap fitur punya app sendiri, jadi tiap orang bekerja di folder sendiri dan konflik Git jarang terjadi. Model `Post` ada di `core` karena dipakai bersama.

---

## 4. Bagaimana program berjalan

### 4.1 Alur satu permintaan (request)

1. Pengguna membuka alamat, misalnya `/mading/?kategori=sale`.
2. Django mencocokkan alamat itu lewat `config/urls.py`, lalu diteruskan ke `urls.py` milik app yang sesuai (`mading/urls.py`).
3. Alamat tersebut menunjuk ke sebuah **view** di `mading/views.py`.
4. View mengambil data dari database lewat model (`Post.objects.filter(...)`).
5. Data dikirim ke template (`mading/daftar.html`) yang meng-*extend* `base.html`.
6. HTML hasil render dikirim kembali ke browser.

### 4.2 Alur aksi (misalnya "Aku yang beliin")

1. Pengguna menekan tombol di dalam form, browser mengirim **POST** ke `/jastip/<id>/ambil/` (form wajib memuat `{% csrf_token %}`).
2. View mengecek: sudah login? postingan masih berstatus `open`? bukan postingan miliknya sendiri?
3. Jika lolos, status diubah menjadi `diambil` dan `taken_by` diisi pengguna tersebut.
4. View mengarahkan (`redirect`) kembali ke halaman daftar atau detail.

### 4.3 Alur login

1. Daftar: form membuat `User` baru. Django otomatis mengubah password jadi hash, password asli **tidak pernah** disimpan.
2. Masuk: `authenticate()` mencocokkan username dan password, lalu `login()` menyimpan sesi.
3. Halaman yang butuh login dijaga `@login_required`. Jika belum masuk, Django mengarahkan ke `/masuk/?next=<alamat tadi>` sehingga setelah login pengguna kembali ke tempat semula (atur `LOGIN_URL` di `settings.py`).
4. Keluar: `logout()` membersihkan sesi, dikirim lewat POST.

---

## 5. Database

Dua tabel utama, didefinisikan sebagai **model** Django. Semua fitur berbagi satu tabel `Post` supaya sederhana.

### User (di `akun/models.py`)

Memakai model bawaan Django yang diperluas (`AbstractUser`), jadi sudah punya username, password, dan nama. Kolom tambahan:

| Kolom | Keterangan |
|---|---|
| wa | nomor WhatsApp untuk tombol "Hubungi" |

> **Penting:** model User kustom harus ditentukan **sebelum** `migrate` pertama kali (atur `AUTH_USER_MODEL` di `settings.py`). Kalau terlambat, database harus dibuat ulang. Ini tugas pada tahap 1.

### Post (di `core/models.py`)

| Kolom | Keterangan |
|---|---|
| user | pembuat postingan (ForeignKey ke User) |
| tipe | `pinjam`, `jastip`, atau `mading` |
| kategori | pinjam: `butuh` / `tawar`. mading: `sale` / `jasa` / `hilang`. jastip: tempat (`kantin` / `print`) |
| judul | judul singkat |
| detail | keterangan |
| harga | harga (mading) atau upah (jastip), boleh kosong |
| lokasi | boleh kosong |
| status | lihat bagian 5.1 |
| taken_by | pengguna yang mengambil (ForeignKey ke User), kosong jika belum ada |
| created_at | waktu dibuat |
| expires_at | hanya untuk `mading`, batas waktu tayang |

`id` dibuat otomatis oleh Django.

### 5.1 Status tiap tipe

- **pinjam:** `open` → `diproses` → `selesai`
- **jastip:** `open` → `diambil` → `selesai`
- **mading:** tidak pakai status. Postingan tampil selama `expires_at` belum lewat. Query: `Post.objects.filter(tipe="mading", expires_at__gt=timezone.now())`.

Pastikan `TIME_ZONE = "Asia/Jakarta"` dan `USE_TZ = True` di `settings.py` supaya hitungan waktu Mading benar.

### 5.2 Aturan migrasi

Django mencatat perubahan tabel dalam file migrasi (`makemigrations`, lalu `migrate`).

- Hanya **pemegang model** (A) yang membuat dan meng-commit file migrasi.
- File migrasi **ikut di-commit** ke Git.
- Anggota lain: setelah `git pull`, jalankan `python manage.py migrate`.
- Mau tambah atau ubah kolom? Bilang ke A atau buat Issue dulu.

---

## 6. Peta alamat

Alamat diakhiri `/` sesuai kebiasaan Django. Aksi yang mengubah data **harus POST**, bukan GET.

| Alamat | Metode | Fungsi | Login? |
|---|---|---|---|
| `/` | GET | Redirect ke `/mading/` | Tidak |
| `/masuk/` | GET, POST | Login | Tidak |
| `/daftar/` | GET, POST | Registrasi | Tidak |
| `/keluar/` | POST | Logout | Ya |
| `/saya/` | GET | Postingan milikku dan yang kuambil | Ya |
| `/mading/` | GET | Daftar postingan aktif | Tidak |
| `/mading/baru/` | GET, POST | Bikin postingan | Ya |
| `/mading/<id>/` | GET | Detail | Tidak |
| `/mading/<id>/hapus/` | POST | Hapus milik sendiri | Ya |
| `/pinjam/` | GET | Daftar | Tidak |
| `/pinjam/baru/` | GET, POST | Bikin permintaan atau tawaran | Ya |
| `/pinjam/<id>/` | GET | Detail | Tidak |
| `/pinjam/<id>/ambil/` | POST | Status jadi `diproses` | Ya |
| `/pinjam/<id>/selesai/` | POST | Status jadi `selesai` | Ya |
| `/pinjam/<id>/hapus/` | POST | Hapus | Ya |
| `/jastip/` | GET | Daftar titipan | Tidak |
| `/jastip/baru/` | GET, POST | Bikin titipan | Ya |
| `/jastip/<id>/` | GET | Detail | Tidak |
| `/jastip/<id>/ambil/` | POST | "Aku yang beliin" | Ya |
| `/jastip/<id>/selesai/` | POST | Status jadi `selesai` | Ya |
| `/jastip/<id>/hapus/` | POST | Hapus | Ya |

**Filter** lewat query string, tanpa alamat tambahan:
`/mading/?kategori=sale`, `/pinjam/?jenis=butuh`, `/jastip/?tempat=kantin`.

**Penamaan:** tiap `urls.py` memakai `app_name` dan nama untuk setiap alamat (misalnya `jastip:ambil`), supaya di template cukup menulis `{% url 'jastip:ambil' post.id %}` dan tidak perlu mengetik alamat manual.

---

## 7. Aturan yang harus dipatuhi semua

1. **Cek hak akses di server**, bukan hanya menyembunyikan tombol. Contoh: di view `hapus`, pastikan `post.user == request.user`.
2. **Aksi yang mengubah data = POST**, dan setiap form POST wajib memuat `{% csrf_token %}`.
3. **Halaman daftar boleh publik, aksi wajib login** (`@login_required`).
4. **Postingan tidak ditemukan atau sudah kedaluwarsa** → pakai `get_object_or_404`, jangan biarkan error mentah.
5. **Pesan error harus jelas** (misalnya "Username sudah dipakai", bukan "Gagal"). Manfaatkan validasi bawaan `forms.py`.
6. **Jangan commit** `SECRET_KEY` asli, file `db.sqlite3`, atau folder `venv/`. Semuanya masuk `.gitignore`.
7. **Semua teks tampilan dalam bahasa Indonesia**, kalimat aktif dan singkat. Nama tombol konsisten (misalnya selalu "Aku yang beliin", jangan berganti jadi "Ambil").
8. **Mobile-first:** diuji di layar HP dulu, baru desktop.
9. **Halaman admin Django** (`/admin/`) boleh dipakai untuk mengecek isi database saat pengembangan, bukan sebagai fitur untuk pengguna.

---

## 8. Pembagian tugas

| Anggota | Tanggung jawab | Folder utama |
|---|---|---|
| **A** (isi nama) | Setup proyek, model `Post` dan `User`, migrasi, dan **Mading Kilat** | `core/`, `config/`, `mading/` |
| **B** (isi nama) | **Titip & Pinjam** dan **Jastip** | `pinjam/`, `jastip/` |
| **C** (isi nama) | **Login/registrasi**, `base.html`, CSS umum, README, testing | `akun/`, `templates/`, `static/` |

Kalau butuh mengubah file milik orang lain, bilang dulu di grup atau buat Issue.

---

## 9. Alur kerja GitHub

1. **Branch `main` selalu harus bisa dijalankan.** Jangan commit langsung ke sana.
2. **Satu fitur = satu branch**, dengan nama seperti `feature/mading`, `feature/jastip`, `feature/akun`.
3. Sebelum mulai kerja: `git pull origin main`, lalu `python manage.py migrate`. Sering-sering gabungkan `main` ke branch-mu supaya konflik kecil.
4. Selesai satu bagian → buka **Pull Request**. Minimal **satu teman** me-review sebelum merge.
5. Pesan commit singkat dan jelas, misalnya `Tambah form postingan mading`.
6. Daftar pekerjaan dicatat di tab **Issues** (atau Projects) supaya semua tahu siapa mengerjakan apa.

---

## 10. Urutan pengerjaan

- [ ] **Tahap 1 (paralel):** A membuat proyek Django, app-app kosong, model `User` dan `Post`, lalu migrasi pertama. C membuat `base.html`, CSS umum, dan login. Selesaikan dan push tahap ini lebih dulu supaya yang lain bisa mulai.
- [ ] **Tahap 2 (paralel):** A mengerjakan Mading, B mengerjakan Pinjam dan Jastip, masing-masing di branch sendiri.
- [ ] **Tahap 3:** gabung semua, tes bersama (coba semua alur dari HP), rapikan tampilan.
- [ ] **Tahap 4:** perbarui README (cara menjalankan, screenshot), siapkan presentasi.

---

## 11. Cara menjalankan (rencana, dikonfirmasi setelah kode ada)

```
1. Clone repo
2. Buat virtual environment dan aktifkan
3. pip install -r requirements.txt
4. python manage.py migrate
5. python manage.py runserver
6. Buka alamat lokal yang tampil di terminal
```

---

## 12. Catatan pengembangan lanjutan (di luar MVP)

Hanya dikerjakan kalau semua di atas sudah selesai:

- Verifikasi email kampus
- Fitur "lupa password"
- Notifikasi saat postingan diambil
- Pencarian dan pengurutan
- Foto pada postingan
- htmx untuk aksi tanpa reload