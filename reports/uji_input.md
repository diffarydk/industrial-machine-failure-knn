# Uji Input: 03 vs 04

Dihasilkan oleh `notebooks/05_uji_input.ipynb`.

## Input manual

| kasus        | Type   |   Air [K] |   Process [K] |   rpm |   Torque |   Wear [min] |   Power |   Strain |   temp_diff | aturan       |
|:-------------|:-------|----------:|--------------:|------:|---------:|-------------:|--------:|---------:|------------:|:-------------|
| normal       | M      |       300 |         310   |  1500 |       40 |           50 |    6283 |     2000 |        10   | -            |
| power rendah | L      |       300 |         310   |  1100 |       20 |           50 |    2304 |     1000 |        10   | PWF          |
| power tinggi | M      |       300 |         310   |  2800 |       60 |           20 |   17593 |     1200 |        10   | PWF          |
| overstrain L | L      |       300 |         310   |  1500 |       55 |          220 |    8639 |    12100 |        10   | OSF+TWF?     |
| overstrain H | H      |       300 |         310   |  1600 |       60 |          220 |   10053 |    13200 |        10   | PWF+OSF+TWF? |
| heat diss.   | M      |       300 |         308   |  1300 |       40 |           30 |    5445 |     1200 |         8   | HDF          |
| batas HDF    | M      |       300 |         308.5 |  1379 |       40 |           30 |    5776 |     1200 |         8.5 | HDF          |
| tool wear    | M      |       300 |         310   |  1500 |       40 |          230 |    6283 |     9200 |        10   | TWF?         |

## Keputusan per model

| kasus        | aturan       | 03 @0.5   | 03 @0.2     | 04 bocor   | 04 tanpa bocor   |
|:-------------|:-------------|:----------|:------------|:-----------|:-----------------|
| normal       | -            | -         | -           | -          | -                |
| power rendah | PWF          | -         | -           | -          | -                |
| power tinggi | PWF          | PWF       | PWF         | PWF        | PWF              |
| overstrain L | OSF+TWF?     | OSF       | PWF+OSF     | OSF        | OSF              |
| overstrain H | PWF+OSF+TWF? | PWF+OSF   | TWF+PWF+OSF | PWF+OSF    | TWF              |
| heat diss.   | HDF          | -         | -           | -          | -                |
| batas HDF    | HDF          | -         | -           | -          | -                |
| tool wear    | TWF?         | -         | -           | -          | TWF              |

## Contoh baris nyata dari test

|   idx test | asli   | 03 @0.2   | 04 bocor   | 04 tanpa bocor   |   p04 bocor (label asli) |
|-----------:|:-------|:----------|:-----------|:-----------------|-------------------------:|
|       1991 | TWF    | -         | -          | TWF              |                     0.05 |
|       1992 | TWF    | -         | -          | TWF              |                     0.05 |
|       1968 | HDF    | HDF       | -          | -                |                     0.19 |
|       1969 | HDF    | HDF       | HDF        | -                |                     0.29 |
|       1950 | PWF    | PWF       | PWF        | PWF              |                     0.67 |
|       1951 | PWF    | PWF       | PWF        | PWF              |                     0.57 |
|       1934 | OSF    | OSF       | OSF        | OSF              |                     0.38 |
|       1935 | OSF    | -         | -          | -                |                     0.19 |
|          0 | -      | -         | -          | -                |                     0    |
|         40 | -      | TWF       | -          | TWF              |                     0.05 |
|         41 | -      | HDF       | -          | -                |                     0.05 |

## Perbedaan keputusan pada 2.000 baris test

| label   |   03=1, 04=0 |   03=0, 04=1 |   total beda |
|:--------|-------------:|-------------:|-------------:|
| TWF     |           22 |           18 |           40 |
| HDF     |           20 |            5 |           25 |
| PWF     |            8 |            5 |           13 |
| OSF     |            6 |            4 |           10 |

## Dicek terhadap aturan eksplisit (HDF/PWF/OSF)

| label   | model    |   positif aturan |   TP |   FN |   FP |
|:--------|:---------|-----------------:|-----:|-----:|-----:|
| HDF     | 03 @0.2  |               23 |   22 |    1 |   21 |
| HDF     | 04 bocor |               23 |   16 |    7 |   12 |
| PWF     | 03 @0.2  |               19 |   16 |    3 |    7 |
| PWF     | 04 bocor |               19 |   16 |    3 |    4 |
| OSF     | 03 @0.2  |               19 |   16 |    3 |   10 |
| OSF     | 04 bocor |               19 |   16 |    3 |    8 |

## Catatan

- `TWF?` pada kolom aturan hanya penanda rentang tool wear 200-240, bukan label pasti.
- Threshold 04 dihitung ulang dari OOF `idx_train`; konfigurasi 03 memakai k=3 dan threshold global seperti notebook 03.