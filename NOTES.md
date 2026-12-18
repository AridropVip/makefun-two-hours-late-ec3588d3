# NOTES — u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3

- Bounty: Two Hours Late, One Perfect Excuse
- Deadline: 2026-12-20 07:05 WIB
- Judul usulan: My Body Filed for PTO
- Repo usulan: AridropVip/makefun-two-hours-late-ec3588d3
- Cap: <25 kata (maks 25 di task); gate 1-180 karakter

## Teks final

> Sorry, boss, I just woke up two hours late: apparently my body filed for PTO without telling either of us; I'm on my way.

- Karakter: 121 (gate maks 180)
- Kata: 24 (maks 24)
- Satu baris: ya (tanpa newline di file output)
- Deterministik, tanpa dependensi/jaringan/secret: ya (main.py hanya menulis teks tetap)

## Validasi lokal

LULUS: `python3 main.py` exit 0; `output/entry.txt` = 121 karakter, 24 kata, satu baris, dalam gate 180 dan maks 24 kata; deterministik (2x jalan, byte sama: True). Di grader menulis ke `/output/entry.txt`.
