# Catatan perubahan Kasva

## v68

- **Retur ke pemasok**: catat barang yang dikembalikan ke pemasok dari tab Pembelian → Retur. Stok berkurang otomatis, nilai retur mengurangi hutang ke pemasok, dan retur tercatat di riwayat.
- **Indikator pemakaian penyimpanan** di tab Akun (bagian Cadangan): menampilkan perkiraan data lokal yang terpakai, bar pemakaian, dan peringatan sebelum penyimpanan penuh. Perkiraan browser (`navigator.storage.estimate`) juga ditampilkan bila tersedia.
- **Cadangan terenkripsi**: tombol "Cadangkan terenkripsi" membuat file cadangan yang dikunci password (PBKDF2 + AES-GCM). Saat memulihkan file terenkripsi, aplikasi meminta password-nya. Password yang lupa tidak bisa dipulihkan.
- Manifest PWA dilengkapi `screenshots`, `shortcuts`, `id`, `lang`, dan `categories` agar tampilan pemasangan lebih lengkap.
- README diperbarui: dokumentasi mode pusat (banyak kasir) beserta peringatannya, dan bagian Batasan disesuaikan.
- Ditambahkan berkas `LICENSE` (MIT), `CHANGELOG.md` ini, dan pemeriksa rilis `scripts/check-release.py`.

## v67 dan sebelumnya

Riwayat perubahan sebelum v68 tidak dicatat di berkas ini; lihat riwayat commit repositori.
