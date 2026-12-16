# domain/rules.py

from datetime import datetime
from decimal import Decimal

import pandas as pd

from app.config.settings import FORMATO_FECHA


def convertir_fecha(valor):

    if pd.isna(valor):
        return None

    return datetime.strptime(valor, FORMATO_FECHA).date()


def convertir_entero(valor):

    if pd.isna(valor):
        return None

    return int(valor)


def convertir_decimal(valor, decimales):

    if pd.isna(valor):
        return None

    numero = Decimal(valor)
    redondeado = round(numero, decimales)

    # 🔥 Excel guarda 14.91 como 14.910000000000002: eso se limpia.
    # Si la diferencia es real, no se recorta: se reporta.
    if abs(numero - redondeado) > Decimal("0.0000001"):
        raise ValueError("más decimales de los que guarda la tabla")

    return redondeado
