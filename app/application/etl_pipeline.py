# application/etl_pipeline.py

import pandas as pd

from app.config.settings import (
    COLUMNAS_DECIMAL,
    COLUMNAS_ENTERO,
    COLUMNAS_FECHA,
    MAPA_COLUMNAS
)

from app.domain.rules import (
    convertir_decimal,
    convertir_entero,
    convertir_fecha
)


def run_cleaning(df):

    stats = {}

    def convertir(col, funcion):
        df[col] = pd.Series(
            [funcion(valor) for valor in df[col].tolist()],
            index=df.index,
            dtype=object
        )

    # 1. fechas
    for col in COLUMNAS_FECHA:
        convertir(col, convertir_fecha)

    # 2. enteros
    for col in COLUMNAS_ENTERO:
        convertir(col, convertir_entero)

    # 3. decimales
    for col, decimales in COLUMNAS_DECIMAL.items():
        convertir(col, lambda valor: convertir_decimal(valor, decimales))

    stats["registros"] = len(df)
    stats["cédulas catastrales"] = df["CÉDULA_CATASTRAL"].nunique()
    stats["matrículas"] = df["MATRÍCULA"].nunique()
    stats["propietarios"] = df["DOCUMENTO_PROPIETARIO"].nunique()

    return df, stats


def run_tabla(df):

    tabla = df[list(MAPA_COLUMNAS)].rename(columns=MAPA_COLUMNAS)

    # 🔥 El archivo no trae llave: un predio se repite por cada propietario
    tabla.insert(0, "idregistro", range(1, len(tabla) + 1))

    return tabla
