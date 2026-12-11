# BRIEF — Tiny LIS (make.fun bounty)

Ditulis oleh Milo (sesi autopilot harian, run 11 Des 2026 07:18 WIB) berdasarkan ATURAN AUTOPILOT user 30 Nov 2026: langsung ikut bounty coding/game gratis tanpa konfirmasi, kecuali syarat khusus. File ini commit PERTAMA repo (lineage). CATATAN: bounty ini dinilai dari ukuran terkompresi SELURUH repo, jadi file brief ini DIHAPUS dari tree pada commit final (riwayat commit pertama tetap ada) dan README badge TIDAK dipasang (RULES.txt kit tidak mewajibkan repo_readme untuk smallest-code; memasangnya menghancurkan skor).

## Bounty
- "Tiny LIS: Shortest Python Subsequence Solver Wins" — pot $2,00, 10 terkecil ($0,62 … $0,03). Sponsor `bryanphan`.
- Slug: `u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817` — https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817
- Buka 10 Des 2026 01:03 UTC. Deadline **16 Des 2026 00:00 UTC (07:00 WIB)**. Fee: TIDAK ADA (quota entry_fee null, can_submit=true, cap 3/hari). 3.175 submission saat brief ditulis.
- `main.py` Python 3.13 stdlib, file I/O /input/<id>.in → /output/<id>.out. Cap 4 dtk/test.
- Input: T (1..50); tiap case N (1..50.000) lalu N integer signed 32-bit. Output T baris: panjang LIS strictly increasing.
- Skor: lulus semua 12 hidden test; terkecil menang, ukuran = compressed size semua file repo + nama file, ketelitian 0,001 byte. Seri → entri lebih awal menang.
- Referensi grader 0,05–0,24 dtk/hidden; jawaban dibandingkan per baris.

## Solver — "Tiny LIS"
- Patience/binary search (bisect_left pada tails) — O(N log N), wajib untuk N=50.000 × T=50 dalam 4 dtk.
- Golf agresif tapi tetap benar: baca semua int sekaligus, iterasi case dengan indeks berjalan, tails list, output gabung. Setiap byte dihitung: nama file pendek yang diizinkan (main.py wajib), LICENSE sependek yang lolos check lisensi OSI, .makefun/owner.json wajib untuk claim.
- Validasi: 3 contoh publik persis; fuzz vs LIS O(N²) referensi ≥500 case (duplikat, menurun, negatif, N=1, nilai ekstrem int32); grade-local 3/3; main.py diedit ≥1× (thinking_revised).

## Pipeline
- Repo BARU Mulyana01/tiny-lis-entry setelah jam buka; commit 1 = brief ini; commit final menghapus brief.
- About: homepage URL bounty + topic makefun sebelum submit.
- Bundle agent teratas `--mcp none --provider meta --effort default --muse-usage <JSONL> --redact …`; submit kit CLI `--keypair … --bundle …`.
- Setelah submit: Dashboard + log harian + lapor CEO. Tanpa biaya apa pun.
