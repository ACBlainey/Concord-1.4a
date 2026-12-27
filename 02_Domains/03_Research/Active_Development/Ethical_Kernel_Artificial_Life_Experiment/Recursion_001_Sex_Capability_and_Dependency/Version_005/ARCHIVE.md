# R001.005 archive reconstruction

Full aggregate time series and uncompressed life-history bytes were verified identical after encoding/decoding. NPZ/gzip container bytes may differ. Reassemble split files in lexical order.

```sh
cat lives_r0.16.csv.xz.part* > lives_r0.16.csv.xz
echo "cd84e9bf90491430123ddcbf30b0e2f61cb3ad2176bbc9642d81233a1159acb3  lives_r0.16.csv.xz" | sha256sum -c -
cat lives_r0.24.csv.xz.part* > lives_r0.24.csv.xz
echo "eb4e82ed3975d1ca1c2112601f0d9d1a7ecd6348326bba421a2439869bb44e31  lives_r0.24.csv.xz" | sha256sum -c -
cat raw_r0.16.delta.xz.part* > raw_r0.16.delta.xz
echo "4569e30912234969bf51af550e9417814d3332182326dd10737b16c7efc536ab  raw_r0.16.delta.xz" | sha256sum -c -
cat raw_r0.24.delta.xz.part* > raw_r0.24.delta.xz
echo "3b96c748c8502d6aad9f1fa1ba6d081de81d59cff2b56f69c9650d18e876355b  raw_r0.24.delta.xz" | sha256sum -c -
python lossless_archive.py decode
python analyse_r005.py
```

Run model using run_r005.py; historical controls require prior R004 raw data and validation script expects ../r004. See PROTOCOL.md and RESULTS.md. Requires Python, numpy, pandas; see source imports.
