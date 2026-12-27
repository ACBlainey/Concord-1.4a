# Raw archive reconstruction

Complete 501-tick aggregate histories and individual life history CSVs, lossless. Join and decode:

```bash
sha256sum -c SHA256SUMS.txt
cat lives_r0.16.csv.xz.part00 > lives_r0.16.csv.xz
cat lives_r0.24.csv.xz.part00 lives_r0.24.csv.xz.part01 lives_r0.24.csv.xz.part02 > lives_r0.24.csv.xz
cat raw_r0.16.delta.xz.part00 raw_r0.16.delta.xz.part01 raw_r0.16.delta.xz.part02 raw_r0.16.delta.xz.part03 > raw_r0.16.delta.xz
cat raw_r0.24.delta.xz.part00 raw_r0.24.delta.xz.part01 raw_r0.24.delta.xz.part02 raw_r0.24.delta.xz.part03 raw_r0.24.delta.xz.part04 raw_r0.24.delta.xz.part05 > raw_r0.24.delta.xz
python lossless_archive.py decode
python analyse_r003.py
python validate_r003.py
```

Validator expects the decoded R002 raw NPZ/life CSV files in ../r002 (previous Version_002 directory or symlink). The decoded NPZ values and uncompressed life histories equal executed outputs exactly. Compression container bytes may differ. SHA-256 of reassembled compressed streams:

- `lives_r0.16.csv.xz` (1496608 bytes): `33db7c9caeb029d8fe07c0673cd974fa709b7e47661c0ec7e4bbb075a3108913`
- `lives_r0.24.csv.xz` (4025868 bytes): `304debd72d4e4c76232825861f82b3bb1050bf08e5eee40d2d3ca3315dd816f7`
- `raw_r0.16.delta.xz` (4716740 bytes): `27cdeb43e020bb0734add9ae119094580eb6ab597af942f1b45f31c140923769`
- `raw_r0.24.delta.xz` (8448516 bytes): `82bcdbcdfdc2748bca0a991e20f4c33b33b360c95d29cfac4e7378cb97b0d6d2`

See PROTOCOL.md and RESULTS.md for provenance, assumptions and findings.
