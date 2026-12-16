# domain/validators.py

from datetime import date
from decimal import InvalidOperation

import pandas as pd

from app.config.settings import (
    COLUMNAS_DECIMAL,
    COLUMNAS_ENTERO,
    COLUMNAS_FECHA,
    COLUMNAS_OBLIGATORIAS,
    LARGOS_TEXTO,
    MAPA_COLUMNAS
)

from app.domain.rules import (
    convertir_decimal,
    convertir_entero,
    convertir_fecha
)


def validar_columnas(df):

    faltantes = [col for col in MAPA_COLUMNAS if col not in df.columns]
    nuevas = [
        col for col in df.columns
        if col not in MAPA_COLUMNAS and col != "FILA_EXCEL"
    ]

    if faltantes or nuevas:
        raise ValueError(
            f"El archivo cambió de forma. Faltan: {faltantes}. Nuevas: {nuevas}"
        )


def detectar_filas_corruptas(df):

    motivos = {}

    def fila_corrupta(row):

        errores = []

        # 1. obligatorias
        for col in COLUMNAS_OBLIGATORIAS:
            if pd.isna(row[col]):
                errores.append(f"{col} vacía")

        # 2. textos que no caben en la tabla
        for col, largo in LARGOS_TEXTO.items():
            if not pd.isna(row[col]) and len(row[col]) > largo:
                errores.append(f"{col} demasiado larga")

        # 3. la cédula catastral solo lleva números
        cedula = row["CÉDULA_CATASTRAL"]
        if not pd.isna(cedula) and not cedula.isdigit():
            errores.append("CÉDULA_CATASTRAL no numérica (columna corrida)")

        # 4. fechas
        for col in COLUMNAS_FECHA:
            try:
                convertir_fecha(row[col])
            except ValueError:
                errores.append(f"{col} no es una fecha válida")

        # 5. enteros
        for col in COLUMNAS_ENTERO:
            try:
                numero = convertir_entero(row[col])
                if numero is not None and not 0 <= numero <= 2147483647:
                    errores.append(f"{col} fuera de rango")
            except ValueError:
                errores.append(f"{col} no es un número entero")

        # 6. decimales
        for col, decimales in COLUMNAS_DECIMAL.items():
            try:
                numero = convertir_decimal(row[col], decimales)
            except (InvalidOperation, ValueError):
                errores.append(f"{col} no es un número válido")
                continue

            maximo = 100 if col == "PROINDIVISO" else 9999999999999
            if numero is not None and not 0 <= numero <= maximo:
                errores.append(f"{col} fuera de rango")

        # 🔥 El motivo se guarda aparte: apply trabaja sobre una copia de la fila
        if errores:
            motivos[row.name] = ", ".join(errores)
            return True

        return False

    mask_corruptas = df.apply(fila_corrupta, axis=1)

    # 🔥 Solo fila y motivo: el archivo trae nombres y documentos reales
    df_corruptas = df.loc[mask_corruptas, ["FILA_EXCEL"]].copy()
    df_corruptas["__errores__"] = [motivos[i] for i in df_corruptas.index]

    df_validas = df[~mask_corruptas].copy()

    return df_validas, df_corruptas


def detectar_avisos(df):

    def filas(mask, aviso):
        parte = df.loc[mask, ["FILA_EXCEL"]].copy()
        parte["AVISO"] = aviso
        return parte

    matricula = df["MATRÍCULA"]
    sin_matricula = matricula.isna() | (matricula == "0")
    fechas = df["FECHA_DE_ESCRITURA"]

    predio = ["CÉDULA_CATASTRAL", "MATRÍCULA"]
    suma = df.groupby(predio, dropna=False)["PROINDIVISO"].transform("sum")

    avisos = [
        filas(sin_matricula, "matrícula vacía o en 0"),
        filas(
            ~sin_matricula & ~matricula.fillna("").str.isdigit(),
            "matrícula con caracteres que no son números"
        ),
        filas(fechas.isna(), "sin fecha de escritura"),
        filas(
            fechas.map(lambda x: x is not None and x.year < 1900).astype(bool),
            "fecha de escritura anterior a 1900"
        ),
        filas(
            fechas.map(lambda x: x is not None and x > date.today()).astype(bool),
            "fecha de escritura futura"
        ),
        filas(df["VALOR_DEL_INMUEBLE"] == 0, "valor del inmueble en 0"),
        filas(
            ~sin_matricula & ((suma - 100).abs() > 0.5),
            "el proindiviso del predio no suma 100"
        ),
        filas(
            ~sin_matricula
            & df.duplicated(predio + ["DOCUMENTO_PROPIETARIO"], keep=False),
            "propietario repetido en el mismo predio"
        )
    ]

    return pd.concat(avisos, ignore_index=True)
