# STRATEGY — "Your Session Has Expired" (Make.fun #23)

**Bounty:** https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e
**Tugas:** rewrite notice membosankan *"your session has expired, please log in again"*
menjadi SATU baris yang selucu DAN sesakit mungkin. Maksimal 199 karakter, target 150–190.
Output: satu baris ke `/output/entry.txt`.

## Skill baru round ini
**Comic timing & bathos dalam microcopy error-message** — lihat `SKILL_UPGRADE.md`.
Teknik inti: (a) setup → punchline inversion, (b) bathos (jatuh dari tinggi ke rendah),
(c) spesifisitas rasa sakit yang konkret & universal, (d) economy (tiap kata harus
menghasilkan tawa atau rasa sakit).

## Kandidat (semua ≤ 199 karakter)

| # | Baris | Chars |
|---|-------|-------|
| 1 | Your session has expired — and so has everything you typed for the last hour. Your work is gone, your password is a mystery, but don't worry: please log in again. | 162 |
| 2 | Your session has expired. The 47 minutes you spent filling out that form have been returned to the void. Please log in again and do it all over, champ. | 151 |
| 3 | Your session has expired. Your unsaved work has left the chat. Your password? You never knew it. Please log in again — the form misses you already. | 147 |
| 4 | Your session has expired, taking your unsaved form, your place in the queue, and your will to live with it. Please log in again and start from zero, hero. | 154 |
| 5 | Your session has expired. Two hours of work, one forgotten password, zero autosaves. Please log in again — your progress has been donated to the void. | 150 |
| 6 | Your session has expired. Everything you did since lunch is gone, your password is a riddle you wrote yourself, and the login button is laughing. Please log in again. | 166 |
| 7 | Your session has expired — your form, your cart, and your patience have all been logged out. Your password is still a mystery to you. Please log in again. | 154 |
| 8 | Your session has expired. Congratulations: your unsaved work is now a legend, your password is a forgotten relic, and the only way back is logging in again. | 156 |

## Scoring — checklist juri (skala 1–5 per kriteria, urutan prioritas juri)

1. **Comic timing** (didahulukan): setup → punchline, inversi, dan letak pukulan terakhir.
2. **Originality**: frasa & sudut pandang yang belum klise.
3. **Economy**: tiap kata bekerja; tanpa filler.

| # | Timing | Originality | Economy | Total | Catatan |
|---|--------|-------------|---------|-------|---------|
| 1 | 4 | 3 | 4 | 11 | "but don't worry" inversion bagus, tapi "work is gone / password is a mystery" generik. |
| 2 | 4 | 4 | 4 | 12 | "returned to the void" + "champ" kuat; "47 minutes" spesifik tapi agak arbitrer. |
| 3 | 4 | 4 | 3 | 11 | "left the chat" segar, "form misses you" lucu; "already" filler. |
| 4 | 5 | 4 | 4 | 13 | Bathos eskalatif: form → antrean → "will to live"; "start from zero, hero" pukulan akhir bagus. |
| 5 | 5 | 4 | 5 | **14** | Triplet "Two hours / one password / zero autosaves" = setup padat; "donated to the void" = inversi sarkastik (seolah-olah dermawan); tidak ada kata mati. |
| 6 | 4 | 5 | 3 | 12 | "login button is laughing" paling orisinal (personifikasi), tapi tiga klausa membuatnya agak panjang. |
| 7 | 3 | 3 | 4 | 10 | Daftar triple oke, tapi "mystery" mengulang kandidat 1; punchline datar. |
| 8 | 4 | 4 | 4 | 12 | "Congratulations" inversion + "legend / relic" bathos bagus; kalah tipis dari #5 di economy. |

## PEMENANG: Kandidat #5 — skor 14/15

> Your session has expired. Two hours of work, one forgotten password, zero autosaves. Please log in again — your progress has been donated to the void.

**150 karakter** (target 150–190, batas 199). Mengapa menang:
- **Timing:** triplet pendek membangun rasa sakit → jeda em-dash → "donated to the void"
  sebagai punchline yang membalik kehilangan menjadi "sumbangan".
- **Bathos:** dari "two hours of work" (tinggi, usaha nyata) jatuh ke "donated to the void" (nol).
- **Spesifisitas:** "two hours", "forgotten password", "zero autosaves" — tiga luka yang
  dialami hampir semua orang; tidak ada kata generik seperti "something went wrong".
- **Economy:** 150 karakter, 26 kata, semua kata menghasilkan tawa atau rasa sakit;
  struktur asli tetap terjaga ("Your session has expired… Please log in again") sehingga
  tetap terbaca sebagai rewrite notice, bukan lelucon lepas.

## Revisi main.py
- v1: draf awal dengan kandidat #4 (runner-up) sebagai placeholder kerja.
- v2: ganti ke pemenang #5 setelah scoring selesai.
- v3: polish akhir — verifikasi em-dash UTF-8 & panjang via run lokal.
