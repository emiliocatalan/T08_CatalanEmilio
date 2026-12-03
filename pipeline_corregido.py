
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler

# Lectura de datos
df = pd.read_csv("datos_vigas_test08.csv")

# Diagnostico de la division original
train_original, test_original = train_test_split(
    df, test_size=0.2, random_state=7
)

grupos_repetidos = (
    set(train_original["beam_id"]) &
    set(test_original["beam_id"])
)

# Variables de entrada y salida
X = df[["L_m", "b_m", "h_m", "E_Pa", "P_N"]].to_numpy()
y = df["delta_mm"].to_numpy()
grupos = df["beam_id"].to_numpy()

# Separacion por grupos
division = GroupShuffleSplit(
    n_splits=1, test_size=0.2, random_state=7
)

idx_train, idx_test = next(division.split(X, y, grupos))

X_train = X[idx_train]
X_test = X[idx_test]

y_train = y[idx_train]
y_test = y[idx_test]

# Comprobacion de grupos
grupos_train = set(grupos[idx_train])
grupos_test = set(grupos[idx_test])

grupos_compartidos = grupos_train & grupos_test

assert len(grupos_compartidos) == 0

# Escalamiento
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

assert scaler.n_samples_seen_ == len(X_train)

np.testing.assert_allclose(
    scaler.mean_, X_train.mean(axis=0)
)

# Referencia fisica de Euler-Bernoulli
L = df["L_m"]
b = df["b_m"]
h = df["h_m"]
E = df["E_Pa"]
P = df["P_N"]

I = b * h**3 / 12

delta_EB_mm = (P * L**3 / (3 * E * I)) * 1000

# Comparacion en test
comparacion = df.iloc[idx_test][
    ["beam_id", "case_id", "delta_mm"]
].copy()

comparacion["delta_EB_mm"] = delta_EB_mm.iloc[idx_test].to_numpy()

comparacion["error_abs_mm"] = np.abs(
    comparacion["delta_mm"] - comparacion["delta_EB_mm"]
)

rmse_EB = np.sqrt(np.mean(
    comparacion["error_abs_mm"]**2
))

# Guardar resultados
comparacion.to_csv("comparacion_EB.csv", index=False)

control = pd.DataFrame({
    "comprobacion": [
        "Vigas compartidas antes",
        "Vigas compartidas despues",
        "Registros train",
        "Registros test",
        "Registros utilizados por el escalador",
        "RMSE Euler-Bernoulli [mm]"
    ],
    "resultado": [
        len(grupos_repetidos),
        len(grupos_compartidos),
        len(X_train),
        len(X_test),
        scaler.n_samples_seen_,
        rmse_EB
    ]
})

control.to_csv("control_resultados.csv", index=False)

print("Vigas train:", sorted(grupos_train))
print("Vigas test:", sorted(grupos_test))
print(control.to_string(index=False))
print("\nPruebas automaticas aprobadas")
