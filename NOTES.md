# One Line, 2027 — ronde 4 (entry pengganti)

## 3 varian kandidat

**V1 (TERPILIH, 143 karakter):**
> By Christmas 2027 Bitcoin hits $250,000, and the same bankers who called it a scam will be selling it to your grandmother as a retirement plan.

**V2 (128 karakter):**
> In 2027 gold passes $5,000 an ounce while the central banks that mocked doomsday preppers quietly buy the metal they laughed at.

**V3 (136 karakter):**
> By June 2027 an AI agent will earn its first million dollars — and spend every cent on more compute, because even machines dream bigger.

## Alasan pilihan V1

Kriteria eksplisit: paling berani + paling spesifik (angka konkret,
waktu jelas), paling orisinal, punchline mendarat di akhir.

- **Paling berani & spesifik:** satu-satunya varian dengan harga
  ekstrem yang terukur ($250,000) DAN tenggat kalender yang tajam
  (Christmas 2027). V2 punya angka ($5,000) tapi emas naik ke $5.000
  terasa lebih "aman" dibanding Bitcoin $250.000; V3 tidak punya angka
  harga/level yang bisa dibantah.
- **Dua ketukan (pola pemenang):** ketukan 1 = harga $250.000;
  ketukan 2 = pembalikan peran — bankir yang dulu menghina Bitcoin
  kini menjualnya. V2 punya pembalikan serupa tapi lebih lemah
  ("quietly buy" tanpa adegan); V3 hanya satu ketukan
  (dapat uang → belanja compute).
- **Adegan/objek spesifik:** "your grandmother as a retirement
  plan" — gambar konkret yang langsung kebayang dan gampang diulang
  besok pagi. V2 ("the metal they laughed at") dan V3 ("dream
  bigger") lebih abstrak.
- **Punchline di akhir:** kalimat menutup dengan ironi yang
  menohok — penjualnya justru para pencemoohnya. V2 menutup dengan
  frasa yang datar; V3 menutup dengan lelucon yang manis tapi tidak
  setajam V1.
- **Hindari klise:** tidak ada "AI akan mengubah segalanya" atau
  "masa depan keuangan" — semuanya konkret: bankir, nenek, rencana
  pensiun, $250.000, Natal 2027.

## Verifikasi

- `python3 main.py` dijalankan 2x; `/output/entry.txt` identik
  (sha256 sama), 143 karakter, satu baris, UTF-8.
- Cek lokal kit: bounty ini tidak punya cek lokal (scorer & reference
  data disimpan di server; RULES.txt: "There is no local grade of
  this competition").
