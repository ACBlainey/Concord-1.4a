# V012 reproducibility / exact raw record

Ordered parts contain the complete losslessly factored final trace, exogenous input, bounds, source, per-seed results, summaries, paired comparisons and validation logs. Raw shape (48,2,3,6,11,120,4,58), uint8 C-order, 529,182,720 bytes; bounds shape (48,2,3,6,11,3), little-endian uint16. Input V009 (48,2,4,120,4,6), uint8. Restore repeated prefixes, kept non-derived ledger fields and exact independent deterministic production-state and stock ledgers. Original hashes:
- raw012.bin: 5c380a8117de086a8521a3689cc72d1dcb88fb7a597deafb764437ae77e57c3f
- worlds.bin: 99af7388b7d3a6dd36f517ea56efd9d20cef1a91b32b3b30500e3bc64d3c8373
- bounds012.bin: 0d078741212ccd23d85b495340325a1c8ce4546b0a14c695bff67996bc918acd

All checks passed after full rerun of protocol following correction of inherited reserve-arm activation guard. Initial failed-analysis/run logs and initial raw SHA retained; only valid final trace is archived as results (initial trace deliberately superseded). 

Python3+NumPy, C++17 compiler. Reassemble and verify:
```sh
cat archive.tar.xz.part* > archive.tar.xz
sha256sum -c archive_sha256.txt
mkdir extracted
tar -xJf archive.tar.xz -C extracted
cd extracted
python archive_r012.py restore
sha256sum raw012.bin worlds.bin bounds012.bin
# Regenerate V011 baseline from exact input and source:
g++ -O3 -std=c++17 model_r011.cpp -o model_r011
./model_r011 > baseline_recheck.log
python analyse_r012.py raw011.bin > analysis_recheck.log
# Independent V012 rebuild and re-execution:
python build_r012.py
g++ -O3 -std=c++17 model_r012.cpp -o model_r012
./model_r012 > run_recheck.log
sha256sum raw012.bin worlds.bin bounds012.bin
```
The previous version's code is included for imports and baseline matching. Generator generate_r009.py reproduces the input; analyse_r012.py reproduces metrics, paired bootstrap, censoring. Original final raw SHA is verified when decoding; underlying inputs and bounds also match. Raw fields and all index orders are in analyse_r012.py. All final adverse cases included. 
