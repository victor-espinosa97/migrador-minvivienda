from app.infrastructure.loaders import load_file
from app.infrastructure.corrupt_exporter import export_avisos, export_corruptas
from app.infrastructure.database import crear_engine
from app.infrastructure.repositories import cargar_tabla

from app.utils.dataframe_utils import (
    clean_columns,
    normalize_nulls,
    quitar_espacios
)

from app.application.etl_pipeline import run_cleaning, run_tabla

from app.domain.validators import (
    detectar_avisos,
    detectar_filas_corruptas,
    validar_columnas
)

from app.config.settings import (
    INPUT_FILE,
    SOLO_VALIDAR,
    TABLA_PREDIO_PROPIETARIO
)


def main():

    print("Leyendo archivo...")
    df = load_file(INPUT_FILE)

    print("\n--- VALIDACIÓN DE LECTURA ---")
    print(len(df), "filas", len(df.columns), "columnas")

    # 🔥 LIMPIEZA BASE
    print("Limpiando columnas...")
    df = clean_columns(df)
    validar_columnas(df)

    print("Normalizando nulls...")
    df = quitar_espacios(df)
    df = normalize_nulls(df)

    # 🔥 Número de fila en el Excel: fila 1 son los títulos
    df["FILA_EXCEL"] = df.index + 2

    print("Detectando filas corruptas...")
    df, df_corruptas = detectar_filas_corruptas(df)

    export_corruptas(df_corruptas)

    # 🔥 ETL SOLO CON DATOS LIMPIOS
    print("Convirtiendo tipos...")
    df, stats = run_cleaning(df)

    print("\nResumen:")
    for k, v in stats.items():
        print(k, v)

    print("\nDetectando avisos...")
    export_avisos(detectar_avisos(df))

    tabla = run_tabla(df)

    if SOLO_VALIDAR:
        print("SOLO_VALIDAR activo: no se tocó la base de datos")
    else:
        print("Conectando a la base de datos...")
        engine = crear_engine()

        print("Insertando en la base de datos...")
        cargar_tabla(engine, TABLA_PREDIO_PROPIETARIO, tabla)

    print("ETL finalizado")


if __name__ == "__main__":
    main()
