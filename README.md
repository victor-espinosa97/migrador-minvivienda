## 🧠 Finalidad de la app

Es un **proceso ETL que carga la base de entrega a Minvivienda (Gestor Catastral) en SQL Server**, en una sola tabla: `PLN001017`. Usa la misma estructura de `detallado-alumnos` y la conexión de `migrador-sisben`.

---

## ⚙️ ¿Qué hace?

1. **Carga datos**: lee el Excel de `data/`, todo como texto
2. **Estandariza**: limpia nombres de columnas, espacios sobrantes y nulos
3. **Valida**: aparta las filas corruptas y sigue con las demás (`output/corruptas_*`). Lo dudoso se carga, pero queda en `output/avisos_*`
4. **Convierte tipos**: fechas, enteros y decimales exactos
5. **Carga en SQL Server**: reemplaza la tabla en una sola transacción. Si algo falla, los datos anteriores quedan como estaban

La app no corrige datos: los reporta con su fila de Excel.

---

## ▶️ Cómo se ejecuta

Requiere ODBC Driver 17 for SQL Server.

```bash
python3 -m venv venv
```

```bash
venv/bin/pip install -r requirements.txt
```

```bash
cp .env.template .env
```

1. Pon en `.env` los datos del servidor.
2. Solo la primera vez, ejecuta `sql/01_minvivienda_schema_sqlserver.sql` conectado a la base de destino. No borra nada.
3. Corre la app desde la raíz del proyecto:

```bash
venv/bin/python main.py
```

Con `SOLO_VALIDAR=1` revisa y reporta sin tocar la base. Para cargar, cambia a `SOLO_VALIDAR=0`.

**Archivo nuevo:** cópialo en `data/` y cambia `INPUT_FILE` en `app/config/settings.py`. La carga reemplaza la anterior.

---

## ⚠️ Lo que hay que saber de los datos

* **Cada registro es un propietario de un predio, no un predio.** El valor y las áreas se repiten completos por cada propietario: sumar `mnvalorinmueble` directamente da una cifra inflada. Para el avalúo total:

```sql
SELECT SUM(mnvalorinmueble * qtproindiviso / 100) FROM PLN001017;
```

* **`idregistro` es un consecutivo**, porque el archivo no trae llave. Cambia en cada carga.
* **`idcedulacatastral` no identifica un predio por sí sola**: varias matrículas la comparten.
* **1.969 fechas de escritura son imposibles** (años del 1 al 1299). Se cargan como vienen, con aviso. Al analizar, filtra `dtfechaescritura >= '1900-01-01'`.
* **Tipo de uso y destino económico son idénticos** en todos los registros.
* **`txdescripcion` viene vacía** en todo el archivo.
* **Contiene nombres y documentos reales** (Ley 1581 de 2012). `data/`, `output/` y `.env` están fuera de git.
