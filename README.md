# Audio Video Analyzer Backend — starter

Backend awal untuk menerima MP3/WAV/MP4 dan mengekstrak audio.
Belum melakukan transkripsi, beat/BPM, deteksi SFX, analisis frame, atau integrasi MCP.

## Endpoint
- `GET /` status server
- `GET /health` pemeriksaan server
- `POST /analyze` unggah file media dengan form field bernama `file`

## Deploy (Render)
1. Masukkan isi folder ini ke repository GitHub.
2. Di Render pilih **New → Web Service** dan hubungkan repository.
3. Pilih runtime Docker (gunakan Dockerfile yang tersedia).
4. Deploy, lalu tes alamat server dengan menambahkan `/health`.

## Keamanan
- Jangan taruh API key di source code atau kirim lewat chat.
- Starter ini belum memiliki autentikasi, rate limiting, antrean pekerjaan, atau penyimpanan permanen. Jangan dipublikasikan untuk penggunaan umum sebelum fitur keamanan ditambahkan.
- Gunakan file uji non-pribadi. Hosting dan layanan AI tambahan mungkin berbayar; minta bantuan wali/orang dewasa sebelum mengaktifkan layanan berbayar.
