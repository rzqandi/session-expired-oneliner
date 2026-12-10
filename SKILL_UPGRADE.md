# SKILL UPGRADE — Round #23

## Skill baru: Comic timing & bathos dalam microcopy error-message

Teknik menulis ulang pesan error membosankan menjadi punchline yang
menyakitkan-lucu. **Baru di round ini** — belum pernah dipakai di entry sebelumnya
(bukan BFS bitset, bukan Dijkstra, bukan micro-story architecture, bukan one-liner
joke ad hoc).

### Yang dipelajari

1. **Setup → punchline inversion (janji manis lalu bantingan).**
   Buka dengan kalimat yang terdengar menenangkan atau formal, lalu banting ke
   arah sebaliknya. Contoh di entry ini: *"Please log in again — your progress
   has been donated to the void."* Kata "donated" membingkai kehilangan sebagai
   tindakan dermawan — inversi yang membuat pukulan terakhir terasa dua kali.
2. **Bathos — jatuh dari tinggi ke rendah.**
   Mulai dari sesuatu yang bernilai tinggi (kerja 2 jam), lalu jatuhkan ke nol
   (void). Semakin tinggi titik awalnya, semakin keras jatuhnya — dan semakin
   lucu sekaligus sakit.
3. **Spesifisitas rasa sakit yang konkret dan dialami semua orang.**
   Bukan "something went wrong" yang generik, tapi luka spesifik: form belum
   tersimpan, password yang dilupakan, autosave yang ternyata nol. Tiga luka
   konkret dalam satu triplet membuat hampir semua pembaca merasa "itu saya".
4. **Economy — tiap kata harus menghasilkan tawa atau rasa sakit.**
   150 karakter, 26 kata, tanpa filler. Kata "already", "very", atau penjelasan
   tambahan dibuang — kandidat #3 kalah poin justru karena satu kata filler.

### Cara diterapkan di entry ini

| Teknik | Penerapan di baris pemenang |
|--------|------------------------------|
| Setup → punchline inversion | "Please log in again — your progress has been **donated to the void**" |
| Bathos | "Two hours of work" → "donated to the void" (usaha nyata → nol) |
| Spesifisitas rasa sakit | "Two hours of work, one forgotten password, zero autosaves" — triplet luka konkret |
| Economy | 150 karakter; struktur notice asli dipertahankan ("Your session has expired… Please log in again") agar tetap terbaca sebagai rewrite, bukan lelucon lepas |

### Bukti penerapan

- 8 kandidat ditulis dan dinilai dengan checklist juri di `STRATEGY.md`
  (comic timing → originality → economy). Pemenang #5 skor 14/15.
- Revisi nyata: kandidat #4 (runner-up) dipakai sebagai draf v1 `main.py`,
  lalu diganti ke pemenang #5 di v2, lalu polish + guard panjang di v3.
