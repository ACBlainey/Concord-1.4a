# V011 exact numerical record and reproducibility

All original simulation fields and output metrics are preserved without lossy approximation. The ordered binary parts of archive.tar.xz contain the complete factored raw ledger, original inputs and bounds, analysis tables, source and validation logs, and this readme/results. Raw shape (48,2,3,5,8,120,4,49), uint8 C-order, 270,950,400 bytes. Bounds shape (48,2,3,5,8,3), uint16 little-endian. Original inputs as V009 uint8 (48,2,4,120,4,6). Restore reconstitutes shared scenario prefixes, deterministic ledgers and every retained raw field including expiry-age bins; original initial stock 12, capacities 36. The archive was verified byte for byte.

SHA256 raw011.bin: ebb8787700dcee4cbf3ee5a463eb2c4447da9b39a82561fe40b8e27bb99d0856  
SHA256 worlds.bin: 99af7388b7d3a6dd36f517ea56efd9d20cef1a91b32b3b30500e3bc64d3c8373  
SHA256 bounds011.bin: bf5604b206f37d881f734787b33338a4d78d9473bd395b41db1ff0e62643c553  

Python 3 + NumPy, C++17 compiler. Reassemble lexically ordered parts and verify:

```sh
cat archive.tar.xz.part* > archive.tar.xz
sha256sum -c archive_sha256.txt
mkdir extracted
tar -xJf archive.tar.xz -C extracted
cd extracted
python archive_r011.py restore
sha256sum raw011.bin worlds.bin bounds011.bin
# Recreate exact V010 baseline traces solely from archived matched input:
g++ -O3 -std=c++17 model_r010.cpp -o model_r010
./model_r010 > baseline_recheck.log
python analyse_r011.py raw010.bin > analysis_recheck.log
# Independently rebuild V011 from byte-identical V010 source, rerun and hash:
python build_r011.py
g++ -O3 -std=c++17 model_r011.cpp -o model_r011
./model_r011 > run_recheck.log
sha256sum raw011.bin worlds.bin bounds011.bin
```

The generator from V009 is included to optionally reproduce input bytes (generate_r009.py). Code dependencies analyse_r010.py, analyse_r009.py and archive_r010.py are included as unchanged source; run V011 analysis using analyse_r011.py. All 11,520 trajectory metrics and cell summaries (discovery/holdout), paired comparisons, hypothetical crossing diagnostics and censored recovery outcomes are archived. Original 3,000-resample paired bootstrap seeds stored in analysis code. No raw trace changed after execution.
