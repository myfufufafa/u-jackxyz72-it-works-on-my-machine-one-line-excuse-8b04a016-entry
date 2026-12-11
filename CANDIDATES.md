# CANDIDATES.md — It Works on My Machine: One Line Excuse (K1 audit QC)

Sponsor: u-jackxyz72. Gate: satu baris, 1–200 karakter. Juri pairwise (z-ai/glm-5.3-flash):
excuse setelah "it works on my machine" > humor sekali baca > hal exact yang berbeda >
jam exact / orang exact yang menyaksikan > relatable. Benchmark: final sponsor sama —
your-mom top-1 0.7779 / top-10 0.7142; cat top-1 0.8243 / top-10 0.7037; median lapangan
0.47; entry kita sebelumnya 0.5007 / 0.5059 (median, generik). Lapangan papan ini:
302 entri, motif jenuh .env (35), warm cache (25), CEO/CFO (16), "since March" (15).

Semua kandidat berawalan "because" (lanjutan langsung dari "it works on my machine").

## 10 kandidat

1. because my laptop is en-US and prod is de-DE, so 1,000.00 parsed as one euro — the CFO watched a €1,000 invoice become €1 at 9:04 a.m.
   (134 chars)
   → PEMENANG (#1). Locale en-US vs de-DE + €1.000→€1 + CFO + 9:04 a.m. Motif 0
   kemunculan di lapangan; humornya aritmetika yang terlihat sekali baca.
2. because the office Wi-Fi only whitelists my laptop's MAC address — the demo died the second the client's CEO opened it on theirs at 9:03.
   (137 chars)
   → FINALIS #3. Kalah dari #1: kegagalan "demo died" generik, tanpa konsekuensi angka.
3. because my laptop's clock runs eleven minutes fast, so the certificate was still valid here and dead everywhere else at 3:04 a.m.
   (129 chars)
   → FINALIS #2. Kalah dari #1: ada jam tapi TANPA orang yang menyaksikan; mekanisme
   sertifikat bentuk trope yang dikenal.
4. because my laptop trusts the self-signed certificate I installed in March and prod never met it — the CTO watched the login fail at 9:04.
   (137 chars)
   → ELIMINASI: "since March" jenuh (15 entri); "login fail" generik.
5. because every test ran as my admin account with a full cart, and the first real user had an empty one — the demo froze in front of the CEO at 9:03.
   (147 chars)
   → ELIMINASI: "froze" generik, mekanisme kegagalan tidak exact.
6. because my laptop has the fonts and prod has none, so the invoice rendered blank — the CFO stared at an empty page at 9:04 a.m.
   (127 chars)
   → ELIMINASI: kalah duel vs #2 — "blank page" visual tapi tanpa angka/konsekuensi.
7. because my laptop runs Node 20 and prod still runs Node 18, so the one new API call I used died on the first real user at 3:04 a.m.
   (131 chars)
   → ELIMINASI: ada jam tapi TANPA orang menyaksikan; "died" generik.
8. because the clocks went back on Sunday and the token expired an hour early everywhere but here — the night shift watched it die at 3 a.m.
   (137 chars)
   → ELIMINASI: keluarga jam 3 a.m. jenuh; "night shift" orang yang kabur.
9. because my laptop autocorrects the typo in the config file and prod reads it raw — the typo has lived there since March, and the CEO found it at 9:04.
   (150 chars)
   → ELIMINASI: mekanisme tidak meyakinkan (laptop tidak autocorrect file config);
   pembaca harus berhenti berpikir — gagal kriteria humor sekali baca.
10. because it only breaks when the laptop lid is closed and it's on battery saver — which is exactly how the CEO demoed it at 9:03.
    (128 chars)
    → ELIMINASI: kondisi, bukan hal yang berbeda; mekanisme paling lemah.

## Duel pairwise (finalis)

- #1 vs #3: #1 menang — konsekuensi angka terlihat (€1.000→€1) + jam DAN orang; #3 tanpa orang.
- #1 vs #2: #1 menang — "demo died" generik vs angka €1.000→€1 yang langsung lucu.
- #1 vs #6: #1 menang — halaman kosong tanpa angka kalah dari aritmetika €1.000→€1.
- #3 vs #2: #3 menang — time-bomb jam/sertifikat lebih presisi dari whitelist jaringan.
- #2 vs #6: #2 menang — MAC address lebih tajam dari font hilang.
- Urutan akhir: #1 > #3 > #2 > #6 > #5 > #4 > #9 > #7 > #8 > #10.

## Pemenang

#1 — because my laptop is en-US and prod is de-DE, so 1,000.00 parsed as one euro — the CFO watched a €1,000 invoice become €1 at 9:04 a.m.
Dibangun di main.py, 134 karakter (verifikasi lokal).
