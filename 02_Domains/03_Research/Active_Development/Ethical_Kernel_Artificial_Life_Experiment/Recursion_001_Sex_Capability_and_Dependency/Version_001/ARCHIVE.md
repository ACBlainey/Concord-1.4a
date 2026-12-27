# Raw archive reconstruction

This directory preserves the complete numerical trajectories and individual life histories using lossless XZ compression. Join parts before decoding:

```bash
sha256sum -c SHA256SUMS.txt
cat lives_r0.16.csv.xz.part00 lives_r0.16.csv.xz.part01 > lives_r0.16.csv.xz
cat lives_r0.24.csv.xz.part00 lives_r0.24.csv.xz.part01 lives_r0.24.csv.xz.part02 lives_r0.24.csv.xz.part03 > lives_r0.24.csv.xz
cat raw_r0.16.delta.xz.part00 raw_r0.16.delta.xz.part01 raw_r0.16.delta.xz.part02 > raw_r0.16.delta.xz
cat raw_r0.24.delta.xz.part00 raw_r0.24.delta.xz.part01 raw_r0.24.delta.xz.part02 raw_r0.24.delta.xz.part03 > raw_r0.24.delta.xz
python lossless_archive.py decode
python validate_r001.py
python analyse_r001.py
```

The decoded NPZ files reproduce every stored array exactly; uncompressed life history CSV bytes are identical. Container bytes may differ. SHA-256 of each reassembled compressed stream:

- `lives_r0.16.csv.xz` (2144476 bytes): `2d7a9a7fbd97cecad9f2f827d4b2b51e4c02628e7b84b93ba610dcadc3b9cd8d`
- `lives_r0.24.csv.xz` (4581996 bytes): `63f725a48651c85b91a89934468204d86c620219970cda31b0a281d7bafc3e68`
- `raw_r0.16.delta.xz` (3648964 bytes): `89c4c4b63edda63f6c84986f75c9202c3a791cb668726a1d7d160fe29d8e83fc`
- `raw_r0.24.delta.xz` (5114360 bytes): `43995078397e2309571ddeddfa73e20e7516ad969ee6743a3f8aef58e4047b0d`

See PROTOCOL.md and RESULTS.md for experimental provenance, assumptions and findings.
