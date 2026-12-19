# Perbandingan Modeling 03 vs 04

Split sama (`seed=42`), test 2.000 baris. Angka dihasilkan oleh `notebooks/04_modeling_perbaikan.ipynb`.

| varian                          | k   |   macro-F1 |   macro-F1 tanpa TWF |   micro-F1 | PR-AUC   |   TP |   FP |   FN | waktu prediksi (s)   |
|:--------------------------------|:----|-----------:|---------------------:|-----------:|:---------|-----:|-----:|-----:|:---------------------|
| 03 apa adanya (k=3, thr 0.5)    | 3   |      0.44  |                0.587 |      0.523 | 0.488    |   29 |   12 |   41 | -                    |
| 03 apa adanya (k=3, thr 0.2)    | 3   |      0.535 |                0.713 |      0.568 | 0.488    |   54 |   66 |   16 | -                    |
| perbaikan, fitur bocor          | 21  |      0.548 |                0.731 |      0.578 | 0.605    |   48 |   48 |   22 | 0.25                 |
| perbaikan, tanpa kebocoran      | 31  |      0.537 |                0.692 |      0.32  | 0.535    |   53 |  208 |   17 | -                    |
| sklearn KNN, fitur bocor        | 21  |      0.548 |                0.731 |      0.578 | 0.605    |   48 |   48 |   22 | 0.06                 |
| acuan: aturan eksplisit dataset | -   |      0.775 |                1     |      0.461 | -        |   70 |  164 |    0 | -                    |

## Figure

![F1 per label](fig_f1_per_label.png)

![Ringkasan metrik](fig_ringkasan_metrik.png)

![PR-AUC vs k](fig_pr_auc_vs_k.png)

## Threshold per label (dipilih dari OOF train)

- **dengan fitur bocor** (k=21): TWF=0.095, HDF=0.238, PWF=0.143, OSF=0.238
- **tanpa kebocoran** (k=31): TWF=0.032, HDF=0.161, PWF=0.129, OSF=0.194

## Hyperparameter

Hanya `k` dan threshold per label yang dicari; sisanya dibekukan.

| Hyperparameter | Nilai di 04 | Status |
|:--|:--|:--|
| `k` | 21 (bocor), 31 (tanpa bocor) | dicari: 13 nilai x 3 seed x 5 fold, PR-AUC OOF |
| metrik jarak | Euclidean | tetap |
| bobot tetangga | uniform | tetap |
| set fitur | 11 kolom / 8 kolom | dua varian dibandingkan |
| penskalaan | z-score dari data latih fold | tetap |
| threshold | per label, dari OOF (lihat di atas) | dicari, maksimisasi F1 per label |
| fold / seed | 5 / 42, 1, 7 | tetap |


## Pemilihan `k` hanya dari baris train (test tidak terpakai)

- Prosedur lama (tiap seed memanggil `split_data` dengan seed berbeda, sehingga test ikut berganti): dengan fitur bocor=21, tanpa kebocoran=21
- Prosedur bersih (fold hanya di dalam `idx_train`): dengan fitur bocor=21, tanpa kebocoran=31
- Varian tanpa kebocoran: PR-AUC OOF di k=21 = 0.429, di k terpilih = 0.434. Keduanya praktis seri, jadi perbedaan pilihan `k` tidak mengubah kesimpulan; yang berubah adalah status prosedurnya (test tidak lagi ikut menentukan `k`).
- Seed 42 memakai fold asli `split_data` (isinya hanya baris train); seed 1 dan 7 membagi ulang `idx_train` lewat `bagi_fold()`. Baris test hanya dipakai di Section 5.


## Catatan

- `TWF` tidak dapat diprediksi dari fitur: 790 baris memiliki tool wear 200-240 menit tetapi hanya 43 yang benar-benar gagal, sehingga F1 ~0 adalah batas data, bukan batas model.
- Baris `acuan` punya 164 FP yang seluruhnya berasal dari `TWF` (aturan `tool wear 200-240` terlalu longgar), sedangkan HDF/PWF/OSF memberi 0 FP dan F1 1.000.
- Threshold `TWF` hasil maksimisasi F1 di OOF tidak stabil: pada model tanpa kebocoran nilainya 1/31 (0.032) dan menghasilkan 208 FP. Menaikkannya ke 0.1 memotong FP menjadi 32 dan menaikkan micro-F1 0.320 -> 0.622, tetapi macro-F1 turun 0.537 -> 0.519 karena F1 `TWF` menjadi 0. Macro dan micro bergerak berlawanan, jadi keduanya tidak bisa dipakai sebagai satu angka ringkas.
- `Power`, `Strain`, dan `temp_diff` mendefinisikan PWF, OSF, dan HDF secara eksak (0 baris selisih pada 10.000 baris), sehingga varian 'fitur bocor' tidak mengukur kemampuan generalisasi. Meski begitu, KNN hanya naik tipis dengan kolom itu (PR-AUC OOF 0.434 -> 0.508), jauh dari F1 1.000 yang bisa dicapai aturan eksplisit.
