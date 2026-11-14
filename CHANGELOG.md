# Catatan perubahan Kasva

## Penomoran versi

Mulai rilis ini, nomor versi yang tampil di aplikasi kembali ke **67** — biar *six seven*. Isinya tetap gabungan semua perubahan v68 dan v69 di bawah; yang berubah hanya nomornya.

## v69

- **Perbaikan sheet kosong di tab Akun**: bagian seperti Cadangan data, Akun kasir, dan Reset data tampil kosong saat dibuka untuk kedua kalinya. Penyebabnya, isi bagian dikembalikan ke tempat yang salah (masuk ke dalam judul bagian) setelah sheet ditutup. Sekarang isi dikembalikan ke posisi semula, dan membuka ulang dengan cepat pun aman. Berlaku untuk semua bagian berbentuk sheet di tab Akun, Produk, dan Laporan.

## v68

- **Retur ke pemasok**: catat barang yang dikembalikan ke pemasok dari tab Pembelian → Retur. Stok berkurang otomatis, nilai retur mengurangi hutang ke pemasok, dan retur tercatat di riwayat.
- **Indikator pemakaian penyimpanan** di tab Akun (bagian Cadangan): menampilkan perkiraan data lokal yang terpakai, bar pemakaian, dan peringatan sebelum penyimpanan penuh. Perkiraan browser (`navigator.storage.estimate`) juga ditampilkan bila tersedia.
- **Cadangan terenkripsi**: tombol "Cadangkan terenkripsi" membuat file cadangan yang dikunci password (PBKDF2 + AES-GCM). Saat memulihkan file terenkripsi, aplikasi meminta password-nya. Password yang lupa tidak bisa dipulihkan.
- Manifest PWA dilengkapi `screenshots`, `shortcuts`, `id`, `lang`, dan `categories` agar tampilan pemasangan lebih lengkap.
- README diperbarui: dokumentasi mode pusat (banyak kasir) beserta peringatannya, dan bagian Batasan disesuaikan.
- Ditambahkan berkas `LICENSE` (MIT), `CHANGELOG.md` ini, dan pemeriksa rilis `scripts/check-release.py`.

## v67 dan sebelumnya

Riwayat perubahan sebelum v68 tidak dicatat di berkas ini; lihat riwayat commit repositori.
