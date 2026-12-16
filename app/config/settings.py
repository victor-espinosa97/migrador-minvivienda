# config/settings.py

import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# 🔥 "1" = valida y reporta sin tocar la base de datos
SOLO_VALIDAR = os.getenv("SOLO_VALIDAR", "0") == "1"

INPUT_FILE = "data/2026-03_18_Base_Entrega_Minvivienda.xlsx"

TABLA_PREDIO_PROPIETARIO = "PLN001017"

TAMANO_LOTE = 10000

FORMATO_FECHA = "%d/%m/%Y %H:%M:%S"

# 🔥 Mapeo Excel -> columnas Riodata, en el orden de la tabla
MAPA_COLUMNAS = {
    "ENTIDAD": "idnitentidad",
    "NOMBRE_ENTIDAD": "nmentidad",
    "TIPO_DOCUMENTO": "cdtipodocumento",
    "DOCUMENTO_PROPIETARIO": "iddocumentopropietario",
    "APELLIDO_PROPIETARIO": "nmapellidopropietario",
    "NOMBRE_PROPIETARIO": "nmnombrepropietario",
    "CÉDULA_CATASTRAL": "idcedulacatastral",
    "MATRÍCULA": "idmatricula",
    "DIRECCIÓN_DEL_INMUEBLE": "txdireccioninmueble",
    "DEPARTAMENTO_INMUEBLE": "cddepartamentoinmueble",
    "MUNICIPIO_INMUEBLE": "cdmunicipioinmueble",
    "FECHA_DE_ESCRITURA": "dtfechaescritura",
    "NÚMERO_DE_ESCRITURA": "nrescritura",
    "TIPO_DE_USO": "cdtipouso",
    "DESTINO_ECONÓMICO": "cddestinoeconomico",
    "VALOR_DEL_INMUEBLE": "mnvalorinmueble",
    "ÁREA_DE_TERRENO": "qtareaterreno",
    "ÁREA_CONSTRUIDA": "qtareaconstruida",
    "PROINDIVISO": "qtproindiviso",
    "DESCRIPCIÓN": "txdescripcion"
}

COLUMNAS_OBLIGATORIAS = [
    "ENTIDAD",
    "NOMBRE_ENTIDAD",
    "TIPO_DOCUMENTO",
    "DOCUMENTO_PROPIETARIO",
    "CÉDULA_CATASTRAL",
    "DEPARTAMENTO_INMUEBLE",
    "MUNICIPIO_INMUEBLE",
    "TIPO_DE_USO",
    "DESTINO_ECONÓMICO",
    "VALOR_DEL_INMUEBLE",
    "ÁREA_DE_TERRENO",
    "ÁREA_CONSTRUIDA",
    "PROINDIVISO"
]

COLUMNAS_FECHA = [
    "FECHA_DE_ESCRITURA"
]

COLUMNAS_ENTERO = [
    "NÚMERO_DE_ESCRITURA"
]

# 🔥 Decimales que guarda la tabla
COLUMNAS_DECIMAL = {
    "VALOR_DEL_INMUEBLE": 2,
    "ÁREA_DE_TERRENO": 2,
    "ÁREA_CONSTRUIDA": 2,
    "PROINDIVISO": 6
}

# 🔥 Mismos largos de sql/01_minvivienda_schema_sqlserver.sql
LARGOS_TEXTO = {
    "ENTIDAD": 15,
    "NOMBRE_ENTIDAD": 100,
    "TIPO_DOCUMENTO": 2,
    "DOCUMENTO_PROPIETARIO": 20,
    "APELLIDO_PROPIETARIO": 150,
    "NOMBRE_PROPIETARIO": 150,
    "CÉDULA_CATASTRAL": 30,
    "MATRÍCULA": 20,
    "DIRECCIÓN_DEL_INMUEBLE": 255,
    "DEPARTAMENTO_INMUEBLE": 2,
    "MUNICIPIO_INMUEBLE": 3,
    "TIPO_DE_USO": 2,
    "DESTINO_ECONÓMICO": 2,
    "DESCRIPCIÓN": 255
}
