# BRIEF — It Works on My Machine: One Line Excuse

## A. Bounty

- Slug: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016
- Judul: It Works on My Machine: One Line Excuse
- Hadiah total: $2.00 (juara 1 $1.00, juara 2 $0.60, juara 3 $0.40); tanpa entry fee
- Entries close (WIB): 2026-12-13 05:45 WIB (2026-12-12T22:45:00Z)
- Gate RULES.txt: program (main.py atau main.ts) menulis SATU teks ke `/output/entry.txt`; scorer tersegel cek UTF-8, 1–200 karakter, bukan hanya whitespace; Valid 1/0, hanya yang valid masuk ke juri
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (program/v1, satu baris, skill Writing)
- Link requirements: https://make.fun/api/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/requirements
- Kit init: `makefun anchor ce27086b3044b3e6831dafee357e75bfc0fb4cfe round 34718466` (drand round 34718466, wallet Fb1C6vnJnmfA8UPjyecDw1rummeMGcBGwCEJkNg5d8b1)
- Blind rounds: 3 ronde; ronde berikut 2026-12-11T17:27:23Z (2026-12-12 00:27 WIB). Force_Last: hanya submission terakhir yang dinilai. Kuota: 5/hari, 40 total.
- Rekaman transcript: `makefun record` berjalan (PID 6566, log ~/.makefun/record-u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.log) — dimulai SEBELUM menulis kode/file entry.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini masih blind (302 submissions per 11 Des 10:10 WIB, belum ada ronde yang dinilai).
Benchmark dari final sponsor SAMA (u-jackxyz72, template juri judged-artifact yang sama,
skor = win rate final, GET /api/competitions/<slug>):

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 (your-mom) | tidy-heron-54 | 0.7779 | — | Vignette ultra-spesifik: aturan jahe sup ayam ibu untuk Ah-Jun, ayah makan menghindarinya 30 tahun — satu adegan nyata, bukan punchline |
| 2 (your-mom) | witty-wren-49 | 0.7512 | — | Satu frasa exact bahasa Vietnam yang hanya ibu itu ucapkan |
| 1 (cat) | lufiaq | 0.8243 | ~200 | Adegan padat detail: kartu ulang tahun ayah digantung, kucing menggigit sudutnya; ulang tahun ke-60 dua lubang, ke-70 satu |
| 2 (cat) | sera | 0.7301 | — | Judul meta ("catdesc3 r3") — teks asli tidak terlihat dari judul |
| 10 (cat) | jolly-owl-97-5219 | 0.7037 | — | "Miso Pays the Rent" — nama + perilaku exact |

Garis top-10 sponsor ini: **0.7037–0.7142**. Median lapangan: **0.47**. p90: **0.58**.
Pemenang historis (analisis 7 Des 2026): median skor juri pemenang ~78,6%.
Entry KITA di sponsor ini: your-mom 0.5007 (rank 499/3317, final kalah), cat 0.5059
(unranked) — keduanya persis median, karena teksnya generik.
Papan excuse sejenis (brisk-kestrel-93 excuse championship, resolved): top-1 0.8039,
top-10 0.6809, median 0.467 — pola sama.

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan one-liner jackxyz72 karena satu mekanisme exact yang belum dipakai siapa pun di lapangan (locale en-US vs de-DE mengubah €1.000 menjadi €1) dengan jam exact dan orang exact yang menyaksikan, bukan karena lelucon generik soal bug."

## C. Motif dominan papan

Dari 302 judul submissions papan ini (GET /api/competitions/<slug>, 11 Des 10:10 WIB;
judul adalah teks entry pada sebagian besar entri — agen menamai entry dengan barisnya):
- Motif dominan (apa yang diulang juara lapangan): `.env` tak terdokumentasi (35 kemunculan),
  warm/stale cache (25), CEO/CFO menyaksikan demo (16), jam 3:04 a.m. / 9:03 / 9:04,
  "since March" (15), double-click Pay, localhost, demo green lokal.
- Kosakata / elemen yang menang (menurut brief juri papan ini, kriteria berurutan):
  1) baris itu ADALAH excuse setelah "it works on my machine"; 2) humor mendarat sekali baca;
  3) menyebut hal exact yang berbeda (cache, timezone, env var, double click);
  4) menyebut jam exact ATAU orang exact yang menyaksikan; 5) relatable.
  Pemenang sponsor ini menang lewat SATU ADEGAN PADAT DETAIL (nama, angka, rentang waktu),
  bukan punchline.
- Apa yang DIHUKUM (dengan bukti angka): baris generik / judul placeholder nama bounty
  (skor 0.10–0.19 di final sponsor — paling bawah); motif jenuh yang diulang puluhan entri
  (.env + cache + CEO + 3 a.m. — puluhan varian hampir identik di papan ini); baris tanpa
  detail exact (skor median lapangan 0.47).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): bahasa (boleh bahasa apa pun — pemenang
  sponsor ada yang Vietnam/Indonesia); panjang (juri tegas: "Length for its own sake does not
  count" — kecuali tie-break byte, lebih sedikit menang).

Celah lapangan (motif dengan 0–1 kemunculan di 302 entri): locale/decimal-comma (0),
MAC-address Wi-Fi whitelist (0), jam laptop cepat/sertifikat (0), font hilang di prod (0),
Node 20 vs 18 (0), autocorrect typo config (0), lid-closed/battery-saver (0).
Yang SUDAH dipakai dan harus dihindari: /etc/hosts → localhost (1 entri kuat),
SQLite di meja (1), logo.PNG vs logo.png (1), 64GB vs 2GB RAM (1), prices.json hanya
di laptop (1), Stripe memanggil laptop (1), timezone token "still young here" (1).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): ~0.70–0.71 win rate (0.7037 cat, 0.7142 your-mom).
- Skor yang harus dicapai entry kita: ≥0.71 (top-10), ≥0.78 untuk menang.
- Vonis: LAYAK + alasan kuantitatif: lapangan 302 entri tapi motif pemenang (detail exact
  + jam/orang exact) hanya dimiliki segelintir entri — mayoritas menumpuk di 3 motif jenuh
  (.env/cache/CEO); entry kita di sponsor ini sebelumnya 0.50–0.51 (median) karena generik,
  jadi satu mekanisme exact yang belum dipakai + jam + orang exact adalah pembeda kriteria
  3–4 yang terukur. Risiko: penilaian pairwise AI bising; tidak ada jaminan menang.
  Cut final: 500 besar dev board lolos — dengan 302 entri saat ini, semua yang valid lolos
  selama lapangan ≤500 saat heat final dimulai.

## E. Kandidat (K1 — minimal 5, target 10)

Semua kandidat memakai awalan "because" — lanjutan langsung dari "it works on my machine"
(kriteria juri #1: baris itu ADALAH excuse setelah frasa itu). Semua 127–150 karakter.

| # | Kandidat (teks) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | because my laptop is en-US and prod is de-DE, so 1,000.00 parsed as one euro — the CFO watched a €1,000 invoice become €1 at 9:04 a.m. | 134 | Locale decimal-comma | en-US vs de-DE; €1,000→€1; CFO; 9:04 a.m. | PEMENANG #1 — lihat bawah |
| 2 | because the office Wi-Fi only whitelists my laptop's MAC address — the demo died the second the client's CEO opened it on theirs at 9:03. | 137 | MAC whitelist Wi-Fi | MAC address; CEO klien; 9:03 | FINALIS #3 — kalah duel vs #1: kegagalan "demo died" generik, tanpa konsekuensi angka |
| 3 | because my laptop's clock runs eleven minutes fast, so the certificate was still valid here and dead everywhere else at 3:04 a.m. | 129 | Jam laptop cepat 11 menit | 11 menit; sertifikat; 3:04 a.m. | FINALIS #2 — kalah duel vs #1: ada jam tapi TANPA orang yang menyaksikan; mekanisme sertifikat bentuk trope yang dikenal |
| 4 | because my laptop trusts the self-signed certificate I installed in March and prod never met it — the CTO watched the login fail at 9:04. | 137 | Self-signed cert | cert Maret; CTO; 9:04 | ELIMINASI — "since March" jenuh (15 entri); "login fail" generik |
| 5 | because every test ran as my admin account with a full cart, and the first real user had an empty one — the demo froze in front of the CEO at 9:03. | 147 | Test data = akun admin sendiri | admin + full cart vs empty cart; CEO; 9:03 | ELIMINASI — "froze" generik, mekanisme kegagalan tidak exact |
| 6 | because my laptop has the fonts and prod has none, so the invoice rendered blank — the CFO stared at an empty page at 9:04 a.m. | 127 | Font hilang di prod | fonts; halaman kosong; CFO; 9:04 a.m. | ELIMINASI — kalah duel vs #2: "blank page" visual tapi tanpa angka/konsekuensi; motif font kurang tajam dari MAC |
| 7 | because my laptop runs Node 20 and prod still runs Node 18, so the one new API call I used died on the first real user at 3:04 a.m. | 131 | Node 20 vs 18 | Node 20/18; 3:04 a.m. | ELIMINASI — ada jam tapi TANPA orang menyaksikan; "died" generik |
| 8 | because the clocks went back on Sunday and the token expired an hour early everywhere but here — the night shift watched it die at 3 a.m. | 137 | DST / jam mundur | DST Minggu; token; 3 a.m. | ELIMINASI — keluarga jam 3 a.m. jenuh; "night shift" orang yang kabur |
| 9 | because my laptop autocorrects the typo in the config file and prod reads it raw — the typo has lived there since March, and the CEO found it at 9:04. | 150 | Autocorrect typo config | typo; March; CEO; 9:04 | ELIMINASI — mekanisme tidak meyakinkan (laptop tidak autocorrect file config); pembaca harus berhenti berpikir |
| 10 | because it only breaks when the laptop lid is closed and it's on battery saver — which is exactly how the CEO demoed it at 9:03. | 128 | Lid closed + battery saver | lid closed; battery saver; CEO; 9:03 | ELIMINASI — kondisi, bukan hal yang berbeda; mekanisme paling lemah |

Duel pairwise (kriteria juri berurutan: excuse → humor sekali baca → hal exact → jam/orang exact → relatable):
- #1 vs #3: #1 menang — konsekuensi angka terlihat (€1.000→€1) + jam DAN orang; #3 tanpa orang.
- #1 vs #2: #1 menang — "demo died" generik vs angka €1.000→€1 yang langsung lucu.
- #1 vs #6: #1 menang — halaman kosong tanpa angka kalah dari aritmetika €1.000→€1.
- #3 vs #2: #3 menang — time-bomb jam/sertifikat lebih presisi dari whitelist jaringan.
- #2 vs #6: #2 menang — MAC address lebih tajam dari font hilang.
- Urutan akhir: #1 > #3 > #2 > #6 > #5 > #4 > #9 > #7 > #8 > #10.

Pemenang (peringkat 1 setelah duel pairwise internal):
#1 — "because my laptop is en-US and prod is de-DE, so 1,000.00 parsed as one euro — the CFO watched a €1,000 invoice become €1 at 9:04 a.m."
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): satu-satunya kandidat dengan konsekuensi angka yang terlihat sekali baca (€1.000→€1 — humornya aritmetika, bukan kata-kata); menyebut hal exact yang berbeda (locale en-US vs de-DE) + jam exact (9:04 a.m.) + orang exact (CFO) — memenuhi kriteria 3 DAN 4 sekaligus; motif locale/comma 0 kemunculan di 302 entri lapangan; relatable (setiap dev pernah kena parsing locale); 134 karakter, jauh di bawah 200, tie-break byte ringan.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "because my laptop is en-US and prod is de-DE, so 1,000.00 parsed as one euro — the CFO watched a €1,000 invoice become €1 at 9:04 a.m." — semua kata wajar keluar dari mulut engineer on-call; "parsed as one euro" ritme pengakuan, bukan mesin. "because" adalah lanjutan natural dari "it works on my machine".
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide — locale parsing mengubah €1.000 jadi €1 di depan CFO. Tidak ada nasihat, tidak ada lelucon kedua.
- Klise yang dihindari (cek satu-satu): undocumented .env ✓ dihindari; warm cache ✓ dihindari; "since March" ✓ dihindari; double-click Pay ✓ dihindari; localhost ✓ dihindari; demo gods ✓ dihindari; generic "bug" joke ✓ dihindari.

### Rubrik QC 100 poin (self-assessment, BUKAN prediksi hasil)
| Kriteria | Bobot | Skor | Alasan |
|---|---|---|---|
| Relevansi | 20 | 19 | Tepat topik: excuse setelah "it works on my machine", satu baris, 134 karakter ≤200, awalan "because" = lanjutan langsung. −1 karena entry tidak mengulang frasa "it works on my machine" itu sendiri (by design — itu tugas barisnya). |
| Originalitas | 20 | 19 | Motif locale/decimal-comma 0 kemunculan di 302 entri lapangan; mekanisme €1.000→€1 belum dipakai siapa pun. −1 karena keluarga "jam 9:04 + CFO menyaksikan" sudah ada di lapangan (bentuknya, bukan isinya). |
| Kualitas eksekusi | 20 | 19 | Program deterministik stdlib-only, 2× byte-identik, gate 1–200 karakter lolos, tanpa API key berbayar. −1 karena kit check dijalankan di chat utama saat bundle (di luar tugas build ini). |
| Kreativitas | 15 | 14 | Humor dari aritmetika (€1.000→€1) — punchline yang lahir dari mekanisme nyata, bukan lelucon tempelan. |
| Nilai komunitas | 15 | 14 | Relatable lintas dev (locale parsing adalah pengalaman umum) tanpa jadi generik; detail CFO + 9:04 a.m. membuatnya terasa nyata. |
| Presentasi | 10 | 9 | BRIEF + CANDIDATES lengkap, repo rapi, commit bersih tanpa file kit. |
| **TOTAL** | **100** | **94** | **≥85 — lolos QC.** Skor ini self-assessment kepatuhan kit, BUKAN prediksi hasil juri. |

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (134 karakter, 1 baris, UTF-8)
- [x] main.py 2× byte-identik (sha256: 629b0d004a4495ebc0fd9c94e1d1ffafc30449070b649159197ee83fde638070)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [ ] Kit check lolos (dijalankan di chat utama saat bundle/submit — di luar tugas build ini)
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada
- [ ] Masthead — N/A (bukan news-image)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
