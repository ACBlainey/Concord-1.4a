# Raw archive reconstruction

Complete 501-tick aggregate histories and individual life history CSVs, lossless. Join and decode:

```bash
sha256sum -c SHA256SUMS.txt
cat lives_r0.16.csv.xz.part00 lives_r0.16.csv.xz.part01 > lives_r0.16.csv.xz
cat lives_r0.24.csv.xz.part00 lives_r0.24.csv.xz.part01 lives_r0.24.csv.xz.part02 lives_r0.24.csv.xz.part03 lives_r0.24.csv.xz.part04 > lives_r0.24.csv.xz
cat raw_r0.16.delta.xz.part00 raw_r0.16.delta.xz.part01 raw_r0.16.delta.xz.part02 raw_r0.16.delta.xz.part03 raw_r0.16.delta.xz.part04 raw_r0.16.delta.xz.part05 > raw_r0.16.delta.xz
cat raw_r0.24.delta.xz.part00 raw_r0.24.delta.xz.part01 raw_r0.24.delta.xz.part02 raw_r0.24.delta.xz.part03 raw_r0.24.delta.xz.part04 raw_r0.24.delta.xz.part05 raw_r0.24.delta.xz.part06 raw_r0.24.delta.xz.part07 raw_r0.24.delta.xz.part08 > raw_r0.24.delta.xz
python lossless_archive.py decode
python analyse_r004.py
python validate_r004.py
```

Validator expects decoded R003 raw NPZ/life CSV files in ../r003 (previous Version_003 directory or symlink). Decoded NPZ values and uncompressed life histories equal executed outputs exactly. Compression container bytes may differ. SHA-256 of reassembled compressed streams:

- `lives_r0.16.csv.xz` (2609920 bytes): `5e01f0babe0feb3c4b39fe2b983109eac44653a0a665d491f066db1fcbddba69`
- `lives_r0.24.csv.xz` (6789168 bytes): `f4147ec5cb4ac24b180f848dd039d7a3c231eabaf4612c05edb7e767c09f13cf`
- `raw_r0.16.delta.xz` (7668412 bytes): `c41f14ab12a59902163a7e89ee54d6003c9d8a4eae5cbe4f407e6a6654e9a38c`
- `raw_r0.24.delta.xz` (13020484 bytes): `0ecd6ff4826d709b89fd633dc0eb46ad11958ba0313297a7ec0ba8e086bf1f20`

See PROTOCOL.md and RESULTS.md for provenance, assumptions and findings.
