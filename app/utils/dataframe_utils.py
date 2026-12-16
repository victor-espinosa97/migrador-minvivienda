# utils/dataframe_utils.py

import numpy as np
import pandas as pd


def clean_columns(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.upper()
    )

    return df


def quitar_espacios(df):

    for col in df.columns:
        df[col] = df[col].map(
            lambda x: x.strip() if isinstance(x, str) else x
        )

    return df


def normalize_nulls(df):

    null_values = ["", " ", "NULL", "None", "nan"]

    return df.replace(null_values, np.nan)


def filas_para_insertar(df):

    columnas = [
        [None if pd.isna(valor) else valor for valor in df[col].tolist()]
        for col in df.columns
    ]

    return list(zip(*columnas))
