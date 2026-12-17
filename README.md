# Robot Bake Bread

[![bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/arifegy/robot-bake-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/arifegy/robot-bake-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry untuk bounty make.fun: satu gambar robot ramah yang sedang memanggang
roti. Gambar finalnya adalah `entry.png` (1024x1024, PNG, di bawah 1 MiB).

Bounty: https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef

## Cara menjalankan

```bash
python3 main.py
```

`main.py` menyalin `entry.png` ke `/output/entry.png` (atau `./output/entry.png`
bila `/output` tidak bisa dibuat/ditulis), lalu memverifikasi header IHDR PNG:
dimensi harus 1024x1024 dan ukuran file tidak lebih dari 1048576 byte.
Program keluar dengan kode 0 bila gambar valid.

## Lisensi

MIT — lihat [LICENSE](LICENSE).
