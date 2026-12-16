# infrastructure/repositories.py

from app.config.settings import TAMANO_LOTE

from app.utils.dataframe_utils import filas_para_insertar


def aislar_error(cursor, query, tabla, lote):

    # 🔥 Fila por fila, solo dentro del lote que falló
    for fila in lote:

        try:
            cursor.execute(query, fila)

        except Exception as row_error:
            print(f"\n💥 FILA CON ERROR en {tabla}: idregistro {fila[0]}")
            print("\n❌ ERROR DETALLE REAL:", row_error)
            raise Exception(f"❌ Fila problemática encontrada en {tabla}")


def insertar_tabla(cursor, tabla, df):

    columnas = list(df.columns)

    query = f"""
        INSERT INTO {tabla} ({",".join(columnas)})
        VALUES ({",".join(["?" for _ in columnas])})
    """

    filas = filas_para_insertar(df)

    for inicio in range(0, len(filas), TAMANO_LOTE):

        lote = filas[inicio:inicio + TAMANO_LOTE]

        cursor.execute("SAVE TRANSACTION antes_lote")

        try:
            cursor.executemany(query, lote)

        except Exception as e:
            print(f"\n💥 ERROR MASIVO DETECTADO en {tabla}:", e)
            print("🔎 Iniciando aislamiento real del error...\n")

            cursor.execute("ROLLBACK TRANSACTION antes_lote")
            aislar_error(cursor, query, tabla, lote)

            raise

    print(f"✅ {tabla}: {len(filas)} registros")


def cargar_tabla(engine, tabla, df):

    conn = engine.raw_connection()

    try:
        cursor = conn.cursor()
        cursor.fast_executemany = True

        # 🔥 Una sola transacción: si algo falla, los datos anteriores siguen intactos
        cursor.execute(f"DELETE FROM {tabla}")

        insertar_tabla(cursor, tabla, df)

        conn.commit()
        print("✅ Transacción confirmada")

    except Exception:
        conn.rollback()
        print("↩️ Transacción revertida: la base quedó como estaba")
        raise

    finally:
        conn.close()
