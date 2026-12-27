# Raw archive reconstruction

Complete 501-tick aggregate histories and complete individual life history CSVs encoded losslessly. Join and decode:

```bash
sha256sum -c SHA256SUMS.txt
cat lives_r0.16.csv.xz.part00 lives_r0.16.csv.xz.part01 > lives_r0.16.csv.xz
cat lives_r0.24.csv.xz.part00 lives_r0.24.csv.xz.part01 lives_r0.24.csv.xz.part02 lives_r0.24.csv.xz.part03 lives_r0.24.csv.xz.part04 > lives_r0.24.csv.xz
cat raw_r0.16.delta.xz.part00 raw_r0.16.delta.xz.part01 raw_r0.16.delta.xz.part02 raw_r0.16.delta.xz.part03 > raw_r0.16.delta.xz
cat raw_r0.24.delta.xz.part00 raw_r0.24.delta.xz.part01 raw_r0.24.delta.xz.part02 raw_r0.24.delta.xz.part03 raw_r0.24.delta.xz.part04 raw_r0.24.delta.xz.part05 > raw_r0.24.delta.xz
python lossless_archive.py decode
python analyse_r002.py
python validate_r002.py
```

Validator expects decoded R001 raw NPZ/life CSV files in ../r001 (place previous Version_001 directory there or create a local symlink). The decoded NPZ values and uncompressed life histories are identical to executed outputs; compression-container bytes may differ. SHA-256 of reassembled compressed streams:

- `lives_r0.16.csv.xz` (2568860 bytes): `5bb8689c61d37a7365895a9cfed692b53cf5330749dbb0c081db951e41112362`
- `lives_r0.24.csv.xz` (6241516 bytes): `af9896f74f8259ecd26dae53a1209b173c498411529b8f8f459ac97753d0a700`
- `raw_r0.16.delta.xz` (5708420 bytes): `7d8292f9e40ce768b649f164950829f0f079c8bcd75e343fbcfc5af81d04264e`
- `raw_r0.24.delta.xz` (8668560 bytes): `e706c846acd46d135ff453093451482b1529abefdd044f98d546fb4e7968bea3`

See PROTOCOL.md and RESULTS.md for provenance, assumptions and findings.
