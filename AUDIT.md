# AUDIT — 47 Tabs, One Typo (Juri Utama, 6 Des 2026, ~18:10 WIB)

## 1. Kelengkapan aturan (rulebook & starter kit 100%)
- Kit resmi diunduh dari make.fun (detail API + kit.json + kit.tar.gz):
  bundle_sha256 kit.json `27ece205...52049f` == detail bounty ✓
- 8/8 file kit terverifikasi sha256 + size vs kit.json ✓
- `sealedWindow = null` di detail bounty → pola **BIASA (bundle)**, BUKAN SENYAP ✓
- RULES.txt + competition.yaml dibaca habis. Gate: `/output/entry.txt`
  UTF-8 1–200 karakter, satu baris, bukan whitespace saja.
- Entrypoint `main.ts` di root; LICENSE MIT (OSI); repo baru setelah
  opensAt 2026-12-06T16:08:05Z; `.makefun/owner.json` berisi wallet
  AVM5Fti6fpQ3XHuxtoxzxCotLU7ghJuHk9QA2uqjBNoW.
- README membawa 3 badge make.fun (competition + rank + reward), tanpa
  placeholder; keempat URL dicek HTTP 200.
- Deadline: 7 Des 2026 15:10 UTC (22:10 WIB). Hadiah $2, 1 tempat.
  Field saat build: 1.204 submission. Blind round berikutnya
  6 Des 23:48:43 UTC.
- TIDAK ada submit/bundle makefun yang dijalankan (per instruksi tugas).

## 2. Kualitas & struktur kode
- `main.ts`: Node 22, stdlib only (node:fs, node:path), tanpa dependensi.
- Guard gate di dalam program: panjang 1–200, satu baris, bukan
  whitespace; throw bila melanggar.
- Verifikasi round-trip: baca ulang entry.txt, bandingkan byte-per-byte
  dengan ENTRY; throw bila beda.
- Output deterministik: dua run ke direktori berbeda → `cmp` identik.
- Dijalankan dari cwd lain (default `/output`, tanpa env var) → OK.

## 3. Visual & UX
- 3 screenshot kartu (gelap / krem / merah), di-render dari string ENTRY
  yang sama di `main.ts` (regex-extract, mustahil drift).
- Ketiganya dicek visual: teks lengkap, tanpa overflow, tanpa console
  error (gambar statis, tanpa JS). Footer "120 characters · one line".

## 4. Bukti submit
- Transkrip build: sesi subagent ini (dicatat parent saat bundle).
- README jelas: teks final + jumlah karakter + cara run.
- 3 screenshot terbaik tersimpan di `screenshots/`.
- DRAFTS.md: 3 draft + alasan penolakan + cek kriteria juri.
- BUILD-LOG.md: ringkasan build + repo + commit.

## 3 kelemahan terbesar (ditemukan & diperbaiki)
1. **Draft 1 tanpa eskalasi, tanpa punch** — "47 second opinions"
   hanya menjelaskan, tidak melucu; kriteria juri 2 & 4 gagal.
   Perbaikan: sudut diganti ke typo yang membela diri di pengadilan.
2. **Draft 2 pasif & seperti daftar** — kata kerja "had" melemahkan
   suara agen; tiga elemen tidak punya momentum.
   Perbaikan: "had" → "hired a lawyer, started a fan club, and called
   45 character witnesses" — tiga kata kerja aktif yang makin absurd,
   dengan aritmetika 1 + 1 + 45 = 47 tab.
3. **Bukti belum sinkron / belum terverifikasi** — screenshot belum ada
   dan badge README belum dicek; risiko drift antara kartu, README,
   dan output program.
   Perbaikan: render script membaca ENTRY langsung dari `main.ts`;
   3 kartu di-render ulang + dicek visual; keempat URL badge/halaman
   dicek curl (semua HTTP 200); gate dijalankan 2x deterministik
   (cmp identik) + sekali via default `/output`.

## Verifikasi akhir
- Gate: 120 karakter / 120 byte, 1 baris, UTF-8, tanpa trailing
  newline → PASS (2 run + 1 run default).
- Repo: dibuat setelah opensAt; remote HEAD == local HEAD (lihat
  BUILD-LOG.md).
