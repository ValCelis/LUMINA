import pandas as pd
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

NOMBRE_ARCHIVO = "citas_medicas-ruido_100000.csv"
RUTA_ENTRADA = RAIZ / "datos" / NOMBRE_ARCHIVO
RUTA_SALIDA = RAIZ / "practica4/resultados/exploracion.json"
RUTA_P2 = RAIZ / "practica2/resultados/analisis_python.json"

PAREJA = "Valeria Celis y Mariana Carrillo"
SEED = 21

CATEGORICA = "especialidad"
NUMERICA = "tiempo_espera_min"

PATRON_EMAIL = r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"
PATRON_TELEFONO = r"^\d{2}-\d{4}-\d{4}$"


def contar_faltantes(df):
    faltantes = df.isna().sum()

    return {
        "total": int(faltantes.sum()),
        "por_columna": {
            c: int(n) for c, n in faltantes.items()
        }
    }


def contar_duplicados(df):
    n = int(df.duplicated().sum())
    n_id = int(df["id"].duplicated().sum())

    print("Filas duplicadas:", n)
    print("ID duplicados:", n_id)

    return {
        "n_filas_duplicadas": n,
        "porcentaje": round(n / len(df) * 100, 2) if len(df) else 0.0
    }


def agrupar_categoria(df):
    grupos = df.groupby(CATEGORICA)[NUMERICA]
    promedios = grupos.mean().dropna()

    alto = promedios.idxmax()
    bajo = promedios.idxmin()

    print("Categoria con promedio mas alto:", repr(alto))
    print("Filas de esa categoria:", grupos.size().loc[alto])
    print("Valores numericos no nulos del grupo:",
          grupos.count().loc[alto])

    return {
        "columna": CATEGORICA,

        "promedio_numerica_1_por_categoria": {
            c: round(float(v), 2)
            for c, v in promedios.items()
        },

        "categoria_promedio_mas_alto": {
            "valor": alto,
            "promedio": round(float(promedios.loc[alto]), 2)
        },

        "categoria_promedio_mas_bajo": {
            "valor": bajo,
            "promedio": round(float(promedios.loc[bajo]), 2)
        }
    }


def validar_regex(columna, patron):
    datos = columna.dropna()
    mascara = datos.str.fullmatch(patron)

    total = len(datos)
    validos = int(mascara.sum())
    invalidos = total - validos

    return {
        "patron_usado": patron,
        "total_no_nulos": total,
        "validos": validos,
        "invalidos": invalidos,
        "porcentaje_invalidos": round(
            invalidos / total * 100, 2
        ) if total else 0.0,
        "ejemplos_invalidos": datos[~mascara].head(5).tolist()
    }


def comparar_p2(df):
    with open(RUTA_P2, encoding="utf-8") as archivo:
        p2 = json.load(archivo)

    bloque = None

    for clave, valor in p2.items():
        if isinstance(valor, dict) and clave.startswith("estadisticas_numerica"):
            if NUMERICA in clave or valor.get("columna") == NUMERICA:
                bloque = valor
                break

    if bloque is None:
        bloque = p2.get("estadisticas_numerica_1")

    if bloque is None:
        raise KeyError(
            "No se encontro el bloque de tiempo_espera_min en P2"
        )

    promedio_p2 = round(float(bloque["promedio"]), 2)
    promedio_p4 = round(float(df[NUMERICA].mean()), 2)

    diferencia = round(promedio_p4 - promedio_p2, 2)

    if diferencia == 0:
        nota = (
            "Los promedios coinciden porque se analiza el mismo "
            "archivo con el mismo criterio, conservando los valores "
            "negativos y excluyendo los faltantes del promedio."
        )
    else:
        nota = (
            "Los promedios no coinciden. Se debe revisar el criterio "
            "de conversion y seleccion de valores numericos utilizado "
            "en la practica 2."
        )

    return {
        "promedio_numerica_1_p2_python": promedio_p2,
        "promedio_numerica_1_p4_pandas": promedio_p4,
        "diferencia": diferencia,
        "nota": nota
    }


def main():
    df = pd.read_csv(
        RUTA_ENTRADA,
        sep="|",
        encoding="utf-8",
        keep_default_na=False,
        na_values=[""]
    )

    resultado = {
        "archivo": NOMBRE_ARCHIVO,
        "pareja": PAREJA,
        "seed": SEED,

        "dimensiones": {
            "filas": int(df.shape[0]),
            "columnas": int(df.shape[1])
        },

        "valores_faltantes": contar_faltantes(df),

        "duplicados": contar_duplicados(df),

        "agrupacion_por_categoria": agrupar_categoria(df),

        "validacion_email": validar_regex(
            df["email"], PATRON_EMAIL
        ),

        "validacion_telefono": validar_regex(
            df["telefono"], PATRON_TELEFONO
        ),

        "comparacion_con_p2": comparar_p2(df)
    }

    RUTA_SALIDA.parent.mkdir(parents=True, exist_ok=True)

    with open(RUTA_SALIDA, "w", encoding="utf-8") as archivo:
        json.dump(
            resultado,
            archivo,
            indent=4,
            ensure_ascii=False,
            allow_nan=False
        )

    print("Dimensiones:", df.shape)
    print("Diferencia con P2:",
          resultado["comparacion_con_p2"]["diferencia"])
    print("Archivo generado:", RUTA_SALIDA)


if __name__ == "__main__":
    main()