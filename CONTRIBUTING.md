\# Panduan Kontribusi — Tim 11 (CYB11)



\## Alur kerja

1\. Satu komponen dikerjakan pada satu branch: `feature/K0X-nama-komponen`.

2\. Branch fitur dibuat dari `develop`.

3\. Semua perubahan ke `develop` dan `main` melalui pull request.

4\. Setiap pull request wajib di-review dan di-approve minimal satu anggota lain.

5\. Merge memakai "Create a merge commit", bukan squash atau rebase, agar riwayat merge tercatat.



\## Konvensi pesan commit

Mengikuti Conventional Commits dengan scope komponen:

\- `feat(k01): ...` — penambahan fitur

\- `fix(config): ...` — perbaikan

\- `test(k04): ...` — pengujian

\- `docs: ...` — dokumentasi

\- `chore: ...` — pekerjaan pendukung



\## Keamanan

\- Jangan commit password, token, atau private key.

\- Kredensial dibaca dari `.env` yang di-gitignore. Nama variabel mengacu pada `.env.example`.

\- Data uji harus dummy, bukan data jaringan asli.



\## Sebelum push

\- Jalankan `pytest -q` dan pastikan lulus.

\- Pastikan `git status` bersih dan tidak ada berkas rahasia yang ikut ter-stage.

