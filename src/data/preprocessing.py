from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data" / "raw" / "ai4i2020.csv"

TARGET = ["TWF", "HDF", "PWF", "OSF"]
FITUR_MENTAH = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]
KOLOM_ANGKA = FITUR_MENTAH[1:] + ["temp_diff", "Power", "Strain"]


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    return pd.read_csv(path)


def build_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    Y = df[TARGET].copy()
    X = df[FITUR_MENTAH].copy()

    X["temp_diff"] = X["Process temperature [K]"] - X["Air temperature [K]"]
    X["Power"] = X["Rotational speed [rpm]"] * np.pi / 30 * X["Torque [Nm]"]
    X["Strain"] = X["Tool wear [min]"] * X["Torque [Nm]"]

    for tipe in ["L", "M", "H"]:
        X[f"Type_{tipe}"] = (X["Type"] == tipe).astype(int)

    return X.drop(columns=["Type"]), Y


def split_data(
    Y: pd.DataFrame, seed: int = 42, test_size: float = 0.2, n_folds: int = 5
) -> tuple[np.ndarray, list[np.ndarray]]:
    rng = np.random.default_rng(seed)
    idx_test = []
    folds = [[] for _ in range(n_folds)]
    giliran = 0

    for posisi in Y.groupby(TARGET).indices.values():
        acak = rng.permutation(posisi)
        n_test = round(len(acak) * test_size)
        idx_test.extend(acak[:n_test])

        for nomor in acak[n_test:]:
            folds[giliran % n_folds].append(nomor)
            giliran += 1

    return np.array(idx_test), [np.array(f) for f in folds]


def scale(
    X_fit: pd.DataFrame, X_other: pd.DataFrame, kolom: list[str] = KOLOM_ANGKA
) -> tuple[pd.DataFrame, pd.DataFrame]:
    X_fit, X_other = X_fit.copy(), X_other.copy()
    mean = X_fit[kolom].mean()
    std = X_fit[kolom].std()

    X_fit[kolom] = (X_fit[kolom] - mean) / std
    X_other[kolom] = (X_other[kolom] - mean) / std
    return X_fit, X_other


if __name__ == "__main__":
    X, Y = build_features(load_data())
    print(type(X))
    print(type(Y))
    idx_test, folds = split_data(Y)
    print(len(idx_test), [len(f) for f in folds])
    print(Y.iloc[idx_test].sum())
