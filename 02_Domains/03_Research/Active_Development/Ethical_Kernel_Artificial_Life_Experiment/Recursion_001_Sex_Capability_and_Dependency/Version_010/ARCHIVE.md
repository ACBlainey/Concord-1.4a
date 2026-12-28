# V010 reproducibility and exact trace archive

This directory includes the preregistered protocol, source code, summary and logs, and ordered binary pieces of a tar.xz archive. The archive includes the numerical outputs (summary.csv, seed_metrics.csv, paired.csv, metrics.npz), exact factored trace (factor_raw.npz), original input and bounds within the factor, the old and new code and the three validation logs. No lossy compression or removal of unfavorable runs. Git's binary blobs are limited to 256 KiB per piece for reliable transfer. Concatenate in lexical order into archive.tar.xz, verify against archive_sha256.txt, then extract in a separate directory:

```sh
cat archive.tar.xz.part* > archive.tar.xz
sha256sum -c archive_sha256.txt
mkdir extracted
tar -xJf archive.tar.xz -C extracted
cd extracted
python archive_r010.py restore
sha256sum raw010.bin worlds.bin bounds010.bin
# Reproduce V009 baseline and V010 analyses, using pristine stored inputs.
g++ -O3 -std=c++17 model_r009.cpp -o model_r009
./model_r009 > baseline_recheck.log
python analyse_r010.py > analysis_recheck.log
# Independently rerun V010 on matched worlds:
g++ -O3 -std=c++17 model_r010.cpp -o model_r010
./model_r010 > run_recheck.log
sha256sum raw010.bin
```

Python 3 + NumPy and a C++17 compiler required. Raw record shape (48,2,3,3,10,120,4,44), uint8 C-order; bounds uint16 little-endian shape (48,2,3,3,3); original V009 world input uint8 shape (48,2,4,120,4,6). Field labels and index order are defined in analyse_r010.py, imported V009 source and generator. The quiet trajectory and crisis suffix are retained; identical prefixes are factored, deterministic stock/accounting fields reconstructed from initial inventories, exogenous values, and retained non-derived fields. Exact expiry-age quantities retained. Original raw byte count 182,476,800. The decoder verifies SHA-256 against the independently saved raw hash, and compares input and bound files if they already exist. The validated raw hash is 615d4663e63480979953c705bada96f940302867ea31cdc899e2a5a7143cdfaf. 
