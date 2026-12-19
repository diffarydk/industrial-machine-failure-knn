# Industrial Machine Failure (KNN)

## Tujuan

Selama beroperasi, setiap mesin memiliki karakteristik:

1. Temperatur udara di sekitar mesin
2. Temperatur proses mesin
3. Kecepatan rotasi
4. Torsi
5. Tingkat keausan alat

Pembuatan ini bertujuan untuk mengembangkan sistem klasifikasi multi-label menggunakan algoritma K-Nearest Neighbors (KNN) untuk mengidentifikasi lima jenis kegagalan mesin berdasarkan data operasional.

Tugas besar ini juga membandingkan implementasi KNN yang dibangun dari awal menggunakan Python dengan implementasi KNN dari scikit-learn untuk mengevaluasi kesesuaian hasil prediksi, performa klasifikasi, dan efisiensi komputasi.

## Sumber Data

<https://archive.ics.uci.edu/dataset/601/ai4i>

## Metrik

**Feature:**

- Type (L (Low), M (Medium), H (High))
- Air temperature (Kelvin)
- Process temperature (Kelvin)
- Rotational speed (Revolution Per Minute)
- Torque (Newton meter)
- Tool wear (Minute)

**Target:**

- Tool Wear Failure (TWF)
- Head Dissipation Failure (HDF)
- Power Failure (PWF)
- Overstain Failure (OSF)

## Cara Menjalankan

Saya menggunakan versi Python 3.13.2 pada project ini.
