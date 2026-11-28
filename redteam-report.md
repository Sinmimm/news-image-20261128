# Red-team report — news-image-20261128

**Reviewer:** independen (bukan builder) · **Tanggal:** 29 Nov 2026 ~03:40 WIB
**Target:** `~/workspace/makefun/news-image-20261128/`, commit lokal `b0af64c`
("news-image-20261128: 50 stories, 11 regions, 24 fields — front-page image")
**Catatan git:** working tree KOTOR — `STORIES.md` termodifikasi setelah commit
(header tally fix, belum di-commit). Lihat §1.5.
**Metode:** baca `entry.png` (visual penuh), `compose_frontpage.py` (lengkap,
992 baris), `STORIES.md` (saat ini), `research/r1–r3.md`, `top1/2/3.webp`
(visual), `main.py`, `.makefun/owner.json`. Semua temuan diukur dari teks
skrip + render, bukan dari klaim builder.

---

## 1. COUNTS — PASS (dengan satu koreksi header yang sudah dibuat)

| Ukuran | Nilai | Status |
|---|---|---|
| `entry.png` | 1024 × 1024 px, RGB | ✅ |
| `entry.png` | **220.110 byte** | ✅ ≤ 300.000 (target) dan ≤ 1.048.576 (cap kit) |
| sha256 `entry.png` | `e673b756f76a323534f783e1e6a1d5f56c41544bb445971318ec0464373b8d8e` | tercatat, belum bisa diverifikasi ulang (§7) |
| Cerita | 50 | ✅ |
| Panel berilustrasi | 15 (hero 4 + grid 11, baris 4+4+3) | ✅ |
| Brief bernomor | 35 (16–50; kolom kiri 18, kanan 17) | ✅ |
| Region | 11 | ✅ |
| Field | 24 | ✅ |

### 1.1 Region — dihitung ulang dari penugasan per cerita (skrip + STORIES.md)

| Region | Hitung | | Region | Hitung |
|---|---|---|---|---|
| EUROPE | 7 | | EAST ASIA | 7 |
| E. EUROPE | 6 | | SE ASIA | 2 |
| MIDDLE EAST | 7 | | OCEANIA | 3 |
| AFRICA | 7 | | N. AMERICA | 4 |
| SOUTH ASIA | 1 | | LATIN AMERICA | 4 |
| | | | WORLD | 2 |

Jumlah = 50 ✅. Strip "BY REGION" di halaman sama persis dengan angka ini ✅.
`build()` juga meng-assert `sum(regions)==50` dan `len(regions)==11` ✅.

### 1.2 Field — dihitung ulang dari penugasan per cerita

War & security 8 · Elections 6 · Sport 6 · Diplomacy 4 · Politics 3 ·
Disasters 2 · Football 2 · Markets 2 · Obituary 2 · Disaster 1 · Science 1 ·
Courts 1 · Tech 1 · Culture 1 · Migration 1 · Health 1 · Motorsport 1 ·
Weather 1 · Justice 1 · Maritime 1 · Trade 1 · Economy 1 · Security 1 ·
Cricket 1. Jumlah = 8+6+6+4+3+2+2+2+2 + 15×1 = **50** ✅, 24 field ✅.
Strip "BY FIELD" di halaman (diurutkan jumlah desc, 2 baris) sama persis ✅.
`build()` meng-assert `sum(fields)==50` dan `len(fields)==24` ✅.

### 1.3 Perbandingan vs top 3 (live 29 Nov 03:21 WIB)

| | Kita | #1 el-net | #2 mmo | #3 brisk |
|---|---|---|---|---|
| Cerita | **50** | 40 | 25 | 21 |
| Panel | **15** | 12 | 11 | 11 |
| Region | **11** | 5 grup tampil | 10 | 7 |
| Field | **24** | — | 12 | 9 |
| Byte | **220.110** | 665.129 | 232.547 | 294.072 |
| Judge | — (belum submit) | 990217 | 989625 | 989191 |

Kita unggul terukur di semua sumbu vs #1, dan byte lebih kecil dari #1
maupun #2 (menang tie-break bila seri). ✅

### 1.4 Asal angka header STORIES.md — SUDAH DIPERBAIKI (tapi belum di-commit)

Header STORIES.md di commit `b0af64c` sempat SALAH: Elections 7 / Sport 7 /
Diplomacy 5 / Politics 4 / Disasters 3 (jumlahnya 55, bukan 50). Header
saat ini di working tree SUDAH benar (Elections 6 / Sport 6 / Diplomacy 4 /
Politics 3 / Disasters 2; jumlah 50) dan cocok dengan hitung ulang saya
di §1.2. **Tapi `git status` menunjukkan `M STORIES.md` — perbaikan ini
belum di-commit.** Snapshot yang di-submit harus memuat perbaikan ini
(lihat B2).

### 1.5 Satu penugasan region yang diperiksa khusus

- Brief #32 All Blacks → OCEANIA (bukan EUROPE walau main di London):
  konsisten dengan STORIES.md, dapat dipertahankan (tim NZ).
- Brief #19 Libya admission → AFRICA: dapat dipertahankan.
- Brief #41 Gulf of Aden → MIDDLE EAST: dapat dipertahankan.

---

## 2. DATE DISCIPLINE — PASS, dengan 3 catatan kecil

Standar: cerita harus terjadi ATAU pertama dilaporkan Sabtu 28 Nov 2026
(zona waktu mana pun). Semua 50 cerita lolos; 7 yang paling berisiko
diperiksa satu per satu:

| # | Cerita | Risiko | Wording di halaman | Putusan |
|---|---|---|---|---|
| 16 | Nizhyn | Serangan Jumat 27 Nov; toll dilaporkan Sabtu | Brief: "Rescue ends at Nizhyn factory: **toll confirmed** at seven dead" | ✅ Jujur — tidak mengklaim serangan terjadi Sabtu. Hero 1 tidak menyebut Nizhyn sama sekali. |
| 10 | Flores M7.7 | Gempa 21:00 UTC Jumat 27 Nov; 05:00 Sabtu waktu setempat | Deck: "struck off Flores **shortly before 05:00 local time on Saturday**" + UTC bar "05:00 Flores 7.7 quake **(local)**" | ✅ Jujur dan eksplisit. |
| 19 | Libya | Kapal tenggelam 22 Nov; pengakuan dilaporkan 28 Nov | Brief: "Kyiv **admits** its Libya ship strike was not cleared with allies" | ✅ Hanya pengakuannya yang diklaim; tanggal tenggelam tidak disebut. |
| 11 | Malinin | Rekor short programme 114.81 = Jumat 27 Nov | Deck hanya klaim kemenangan + 305.31 poin; rekor TIDAK disebut di panel. Rekor 27 Nov justru masuk DATE CHECK. | ✅ Benar. |
| 15 | Macy's | Keputusan penundaan = 25 Nov | Deck: "after a storm forced the first postponement in its history" — hanya paradanya yang diklaim terjadi Sabtu ("stepped off at 8:30 a.m. ET"). | ✅ Benar; keputusan 25 Nov tidak diklaim sebagai berita Sabtu. |
| 34 | Badai | Puncak mati listrik ~900 ribu = Kamis 26 / Jumat 27 Nov | Brief: "Hundreds of thousands still without power as storm clean-up begins"; UTC bar: "17:55 UTC **184,000 still dark**" | ⚠️ **Angka Sabtu-nya benar (184.000), tapi headline brief "hundreds of thousands" melebih-lebihkan 184.000** (di bawah 200 ribu). Lihat R1. |
| 23 | Spanyol | Pemungutan suara Minggu 29 Nov | Brief: "Spain **falls silent before** a snap election" — hanya reflection day yang diklaim. | ✅ Benar; hasil 29 Nov masuk DATE CHECK. |

Catatan kecil lain:
- **UTC bar, Kunar:** "~10:00 Kunar school blast" tanpa label zona waktu,
  padahal bar berjudul "SATURDAY IN UTC" dan Flores diberi "(local)".
  10:00 adalah waktu lokal Afghanistan (~05:30 UTC). Pembaca bisa salah
  baca sebagai 10:00 UTC. Tambahkan "(local)" (R3).
- **DATE CHECK** berisi 9 item dan semuanya benar tanggalnya (Spanyol 29 Nov,
  Nations final 29 Nov, USSF-380 29 Nov, OPEC+ 29 Nov, Gaza MSF 27 Nov,
  Bundestag 27 Nov, Mackenzie 27 Nov, Bill 21 27 Nov, Pacific Archer
  26/27 Nov, COP31 22 Nov, rekor Malinin 27 Nov, triple-star 19 Nov,
  pasar tutup Sabtu, helikopter Peru 26/27 Nov, rapat Mekkah 27 Nov). ✅

---

## 3. NUMBERS — 18 angka dicek, 17 PASS, 1 bermasalah (wording)

| Angka di halaman | Sumber cek | Hasil |
|---|---|---|
| 1,246 (hero 1, numbers bar) | Reuters / R1-2; klaim Rusia, label CLAIM di panel | ✅ |
| 141 of 162 (hero 1 deck) | Angkatan Udara Ukraina via AP | ✅ angka benar — **tapi lihat §4, frasanya lift 6 kata** |
| 10 of 22 (hero 2, numbers bar) | CEC Taiwan | ✅ |
| 781,312 / 53.72% (Taipei) | Hanya di catatan STORIES.md, tidak di halaman | — (tidak diklaim) |
| 50 of 88 (hero 3, numbers bar) | Proyeksi ABC | ⚠️ angka benar, tapi bar angka tidak menulis "projected" (deck hero menyebut "ABC News projection"). Lihat R4. |
| 10 dead, 110 hurt Kunar | CNN/AP, angka revisi siang hari | ✅ |
| 21 dead Myanmar (5 anak) | AFP / yayasan penyelamat (saksi hitung 17) | ✅ sesuai STORIES.md; top-1 juga pakai 21 |
| 7.7 Flores | R3 | ✅ |
| 305.31 Malinin | Reuters | ✅ |
| 220.84 Shin Jia | Hanya di catatan, tidak di halaman | — |
| $22.4bn Donghae | AJU Press; deck menulis "full 2.4 GW build is put at about $22.4bn" | ✅ label estimasi benar |
| 18–3 ITLOS | UN News | ✅ |
| 24,236,959 pemilih Aljazair | Hanya "More than 24 million" di halaman | ✅ |
| 21.9% / 20.9% Aljazair 4 p.m. | ANIE via APS | ✅ |
| 184,000 (UTC bar) | MassOutage 17:55 UTC, ~183.638 | ✅ pembulatan wajar |
| 40–10 Wales, 26–8 All Blacks | **TIDAK ada di halaman** (brief 32/33 tanpa skor) | ⚠️ peluang hilang, bukan kesalahan (R6) |
| 4–0 Brentford | Reuters; deck panel 12 | ✅ |
| R$2.12 diesel | **TIDAK ada di halaman** (brief 47 tanpa angka) | ⚠️ peluang hilang (R6) |
| 30 hurt Tirana, 9 hurt Bryansk, ~300 truk Moyale, 8 negara | Reuters / Borkena | ✅ semua cocok |

**Temuan angka:** hanya brief #34 yang bermasalah — "Hundreds of thousands
still without power" untuk 184.000 yang terverifikasi. Perbaiki jadi
"184,000 still without power as storm clean-up begins" (R1).

---

## 4. ORIGINALITY — 1 LIFT ≥6 KATA (BLOCKING), 1 near-miss 5 kata

Metode: setiap headline/deck/brief/baris DATE CHECK di halaman dibandingkan
kata-per-kata (case-insensitive, tanda baca dihapus) dengan teks yang terlihat
di `top1.webp`, `top2.webp`, `top3.webp` dan frasa di `top3-analysis.md`.
Aturan gate: run bersama ≥6 kata = lift.

### 4.1 ❌ LIFT — hero 1, deck (6 kata)

- **Kita:** "Ukraine said **it stopped 141 of 162 drones** Russia sent."
- **Top-1 (#1 el-net), brief #14:** "Kyiv says **it stopped 141 of 162 drones**."
- **Run bersama: "it stopped 141 of 162 drones" = 6 kata.**
- Ini ada di deck HERO 1 — teks paling menonjol di halaman. Wajib ditulis
  ulang sebelum submit (B1). Saran: "Ukraine said 141 of the 162 drones
  Russia sent were downed or jammed." (run tersisa "141 of 162" = 3 kata).

### 4.2 ⚠️ Near-miss — panel 6, deck (5 kata)

- **Kita:** "Saudi air defences intercepted **a cruise missile aimed at
  Riyadh** and a ballistic missile…"
- **Top-3, headline:** "Saudi air defences intercept **cruise missile aimed
  at Riyadh**" (top-2 deck sama).
- **Run bersama: "cruise missile aimed at Riyadh" = 5 kata.**
  Di bawah gate 6 kata, tapi jaraknya 1 kata. Disarankan ditulis ulang
  (R2): "…intercepted a cruise missile headed for Riyadh…".

### 4.3 Near-miss lain (≤4 kata, lolos tapi dicatat)

- "across Peru and Ecuador" (4) — brief 35 vs top-3 El Niño.
- "Samsour in Blue Nile" (4) — brief 36 vs top-3.
- "diesel subsidy for another" (4) — brief 47 vs top-3.
- "Donghae AI data-centre campus" (4) — panel 9 deck vs top-2.
- "12 years of Labor" (4) — sub-headline masthead vs top-2.
- "Gaza MSF clinic strike" (4) — DATE CHECK vs top-2 date check.
- "board a ship" (3) + "then leave" (2) — brief 41 vs top-1 #28
  ("Somali pirates board a ship, then leave"); terputus oleh "in the Gulf
  of Aden".
- "Moe Bye wedding" tidak berurutan di teks kita (terputus "where a").

**Di luar 4.1, tidak ada run ≥6 kata di headline, deck, brief, masthead,
strip angka, maupun DATE CHECK.** Setelah B1 (+R2) diperbaiki, originality
lolos.

---

## 5. LEGIBILITY — PASS, dengan 2 catatan

Dibaca pada render penuh 1024×1024:

- ✅ Masthead, sub-headline, hero 1–4, strip angka, dan judul panel
  terbaca jelas. Tidak ada headline/deck yang terpotong — semua deck hero
  (maks 3 baris) dan grid (maks 3 baris) selesai tanpa ellipsis di render.
- ✅ Baris sumber panel: tidak ada yang tampak terpotong (pemendekan "…"
  di skrip hanya jalan bila melebihi lebar kolom; di render semua sumber
  tampil utuh, termasuk panel 13 yang paling panjang).
- ✅ Brief 16–50: dua kolom 18 baris, tidak ada tumpang tindih antarbaris
  (row 8,5 px, font 8 pt — rapat tapi tidak bertabrakan di render).
- ✅ Peta "WHERE IT HAPPENED": 15 pin bernomor semua terlihat, tidak ada
  yang terpotong tepi. Klaster Asia Timur (pin 2 Taiwan, 9 Donghae,
  11 Tokyo, 10 Flores) dipisah dengan hairline dan label tidak saling
  menimpa (saya cek koordinat proyeksi dari skrip: label 2 di x≈492,
  label 11 di x≈512 — tidak bersentuhan). Pin 8 Falklands di y≈47,7 dari
  tinggi peta 50 px — titiknya menyentuh garis batas bawah peta ~0,7 px,
  tidak terlihat sebagai cacat di render.
- ✅ Scene tidak menyesatkan: panel 4 (Kunar) menggambar bangunan sekolah
  retak + asap, BUKAN serangan — deck menegaskan "An accident, not an
  attack". Panel 5 (pernikahan Myanmar) menggambar rumah + asap, tanpa
  gore. Panel 1 (drone malam) dan 6 (intersepsi) sesuai cerita.
- ⚠️ DATE CHECK 7 pt di kolom sempit (~376 px) adalah teks terkecil di
  halaman; isinya benar (dicek dari skrip, §2) tapi pada skala kecil sulit
  diverifikasi visual — sama seperti top-3. Bukan blocker.
- ⚠️ Pada ~300 px (ukuran yang dilihat juri), brief dan DATE CHECK
  praktis tidak terbaca — tapi ini berlaku sama untuk top-1 (28 brief)
  dan top-2/3. Bukan keunggulan maupun kelemahan relatif.
- Typo kecil: brief 35 "El Nino" tanpa ñ; brief 23 "Sanchez" tanpa aksen
  (R5).

---

## 6. JUDGE CRITERIA — skor jujur vs z-ai/glm-5.3-flash, pairwise

| Kriteria (urut) | Penilaian | Alasan |
|---|---|---|
| (1) Satu hari + tanggal jelas | **Kuat** | Tanggal disebut 4× (top bar, masthead, judul brief, footer). DATE CHECK menunjukkan disiplin tanggal. Risiko sisa: Nizhyn & Flores — keduanya ditangani jujur di teks (§2). |
| (2) Seleksi & keluasan | **Terkuat di papan** | 50 cerita / 11 region / 24 field vs #1 40 / 5 grup / —. Tidak ada top-3 yang punya strip BY FIELD atau 7 angka. |
| (3) Terbaca dari gambar saja, tanpa kontradiksi | **Baik** | Struktur koran standar; sumber bernama di tiap panel. Satu kontradiksi kecil: brief 34 "hundreds of thousands" vs UTC bar "184,000" (R1). |
| (4) Setia, tanpa hype/spekulasi sebagai fakta | **Baik** | Klaim Rusia diberi label CLAIM; proyeksi Victoria disebut proyeksi di deck (tapi tidak di bar angka — R4); "Seoul watches Kim trip" dinyatakan sebagai pemantauan, bukan fakta kunjungan. |
| (5) Craft, terbaca ~300 px, tanpa teks rusak | **Baik** | Layout rapi, konsisten dengan genre top-3; tidak ada teks rusak/overlap. Scene datar sederhana tapi rapi dan relevan. |

**Risiko tunggal terbesar kalah pairwise vs #1 el-net (990217):**
bukan jumlah cerita — kita menang di sana — melainkan **kriteria (1)
bila juri membaca cepat**: Nizhyn (serangan 27 Nov) dan Flores
(21:00 UTC 27 Nov) adalah dua cerita yang *terlihat* seperti dari hari
yang salah, dan #1 tidak punya cerita semacam itu di hero-nya. Teks kita
sudah jujur ("toll confirmed", "05:00 local time on Saturday"), jadi
risikonya kecil — tapi ini satu-satunya celah tempat juri yang ceroboh
bisa mendiskon kita. Mitigasi sudah ada di halaman; tidak ada perbaikan
layout yang disarankan selain memastikan wording itu tidak berubah saat
fix B1.

---

## 7. DETERMINISM — ⚠️ TIDAK TERVERIFIKASI DALAM REVIEW INI

**Status: BLOKIR oleh peringatan keamanan sistem, bukan oleh kegagalan
skrip.** Hasil `exec` pertama review ini gagal execution-risk check;
pemberitahuan sistem melarang menjalankan kontennya dan meminta konfirmasi
user sebelum melanjutkan. Karena itu saya **TIDAK menjalankan**
`compose_frontpage.py` maupun `main.py` dalam review ini, dan **TIDAK
boleh mengklaim** determinisme terverifikasi.

Yang bisa saya katakan dari inspeksi kode saja:
- `compose_frontpage.py`: stdlib + Pillow saja, tanpa network, tanpa jam,
  tanpa randomness; `main()` meng-assert `y <= H`, `size <= 300000`,
  dan mencetak sha256. Secara desain deterministik.
- `main.py`: `shutil.copyfile` polos dari `entry.png` ke
  `MAKEFUN_OUTPUT_DIR` (atau `/output`); ada cek cap 1 MiB. Secara desain
  deterministik.
- `entry.png` yang ada (220.110 byte, sha256
  `e673b756…b8d8e`) konsisten dengan build yang lolos assert ukuran.

**Koordinator WAJIB menjalankan ulang sebelum submit** (B3): jalankan
`compose_frontpage.py` 2× ke direktori sementara dan bandingkan sha256
dengan `entry.png` saat ini; jalankan `main.py` 2× dengan
`MAKEFUN_OUTPUT_DIR` sementara dan bandingkan byte output dengan
`entry.png`. Bila sha berbeda, itu temuan blocking baru.

---

## VERDICT: FIX-DULU

### Blocking (wajib sebelum submit)

- **B1 — Originality (§4.1):** tulis ulang deck hero 1. Ganti
  "Ukraine said it stopped 141 of 162 drones Russia sent." dengan
  kalimat yang memutus run 6 kata, mis. "Ukraine said 141 of the 162
  drones Russia sent were downed or jammed." Lalu render ulang dan
  grep ulang semua headline/deck/brief terhadap teks top-3 (run ≥6 = 0).
- **B2 — Commit STORIES.md (§1.4):** `git add STORIES.md` + commit
  perbaikan header tally (Elections 6 / Sport 6 / Diplomacy 4 /
  Politics 3 / Disasters 2) sebelum repo di-push/submit, supaya snapshot
  yang dikirim konsisten dengan halaman.
- **B3 — Verifikasi determinisme (§7):** koordinator menjalankan ulang
  compose 2× + main.py 2× dan membandingkan sha256/byte. Jangan submit
  bila hasilnya berbeda.

### Disarankan (kerjakan dalam commit fix yang sama — murah, tanpa risiko layout)

- **R1 — Brief 34:** "Hundreds of thousands still without power…" →
  "184,000 still without power as storm clean-up begins" (cocok dengan
  UTC bar dan riset).
- **R2 — Panel 6 deck:** "a cruise missile aimed at Riyadh" →
  "a cruise missile headed for Riyadh" (memutus run 5 kata vs top-2/3).
- **R3 — UTC bar:** "~10:00 Kunar school blast" → "~10:00 Kunar school
  blast (local)" (bar berjudul UTC; Flores sudah berlabel local).
- **R4 — Numbers bar:** "50 of 88 Victoria seats, Coalition" →
  tambah "(proj.)" atau "projected" bila muat; bila tidak muat, biarkan —
  deck hero sudah menyebut proyeksi.
- **R5 — Tipografi:** "El Nino" → "El Niño", "Sanchez" → "Sánchez"
  (brief 35, 23).
- **R6 — Spesifisitas (opsional):** tambahkan skor ke brief 32 (26–8),
  33 (40–10), dan 47 (R$2.12) bila muat tanpa ellipsis — #1 memuat
  skor-skor ini; kita kehilangan sedikit ketajaman tanpa mereka.
  Periksa render setelah menambah; bila terpotong, batalkan.

Setelah B1–B3 selesai (+ R1–R5 bila diambil), entry ini **siap submit**:
50 cerita / 15 panel / 11 region / 24 field / 220 KB — terukur lebih baik
dari #1 di setiap sumbu.
