"""
Practica 5 - Limpieza integral del dataset LUMINA.
Tema: citas_medicas | Pareja: Valeria Celis y Mariana Carrillo | Seed: 21

Ejecutar desde cualquier directorio:
    python practica5/src/limpieza.py
"""

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd


# Rutas relativas a este archivo, no al directorio desde el que se ejecuta.
RAIZ = Path(__file__).resolve().parents[2]
ARCHIVO_ENTRADA = RAIZ / "datos" / "citas_medicas-ruido_100000.csv"
DIRECTORIO_SALIDA = RAIZ / "practica5" / "resultados"
ARCHIVO_CSV_SALIDA = DIRECTORIO_SALIDA / "citas_medicas-limpio.csv"
ARCHIVO_LOG = DIRECTORIO_SALIDA / "log_limpieza.json"

PAREJA = "Valeria Celis y Mariana Carrillo"
SEED = 21

CATEGORICA = "especialidad"
NUMERICA_1 = "tiempo_espera_min"
NUMERICA_2 = "edad_paciente"
COLUMNAS_NUMERICAS = [NUMERICA_1, NUMERICA_2]
COLUMNA_FECHA = "timestamp"
COLUMNA_TELEFONO = "telefono"
COLUMNA_EMAIL = "email"


MESES_ES = {
    "enero": "January",
    "febrero": "February",
    "marzo": "March",
    "abril": "April",
    "mayo": "May",
    "junio": "June",
    "julio": "July",
    "agosto": "August",
    "septiembre": "September",
    "setiembre": "September",
    "octubre": "October",
    "noviembre": "November",
    "diciembre": "December",
}


def cargar_dataset(ruta):
    """Lee el CSV original separado por | y convierte las columnas numéricas."""
    df = pd.read_csv(ruta, sep="|", dtype={"telefono": "string"}, low_memory=False)

    requeridas = {
        CATEGORICA, NUMERICA_1, NUMERICA_2, COLUMNA_FECHA,
        COLUMNA_TELEFONO, COLUMNA_EMAIL
    }
    faltantes = requeridas.difference(df.columns)
    if faltantes:
        raise ValueError(f"Faltan columnas requeridas en el dataset: {sorted(faltantes)}")

    for columna in COLUMNAS_NUMERICAS:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    return df


def eliminar_duplicados(df, log):
    """Elimina filas idénticas en todas las columnas."""
    filas_antes = len(df)
    limpio = df.drop_duplicates().reset_index(drop=True)
    log["duplicados"] = {
        "n_eliminados": int(filas_antes - len(limpio))
    }
    return limpio


def estandarizar_categorica(df, log):
    """Quita espacios y unifica la escritura de la columna categórica."""
    antes = df[CATEGORICA].copy()
    df[CATEGORICA] = (
        df[CATEGORICA]
        .astype("string")
        .str.strip()
        .str.title()
    )
    df[CATEGORICA] = df[CATEGORICA].replace("", pd.NA)

    cambiaron = ((antes != df[CATEGORICA]) & antes.notna()).sum()
    log["categorica"] = {
        "columna": CATEGORICA,
        "n_valores_estandarizados": int(cambiaron),
        "problemas_corregidos": ["MAYUSCULAS", "minusculas", "espacios extra"]
    }
    return df


def traducir_fecha_espanol(valor):
    """Traduce meses escrittos en español y fechas compactas YYYYMMDD."""
    if pd.isna(valor):
        return valor

    texto = str(valor).strip()
    if not texto:
        return pd.NA

    # Ejemplo: 15 de septiembre de 2023 -> 15 de September de 2023
    texto = re.sub(
        r"\b(" + "|".join(MESES_ES.keys()) + r")\b",
        lambda coincidencia: MESES_ES[coincidencia.group(0).lower()],
        texto,
        flags=re.IGNORECASE,
    )

    # Ejemplo: 20240915 -> 2024-09-15
    if re.fullmatch(r"\d{8}", texto):
        texto = f"{texto[:4]}-{texto[4:6]}-{texto[6:8]}"

    return texto


def identificar_formatos_fecha(valores):
    """Registra los patrones de fecha observados en la columna original."""
    encontrados = []
    patrones = [
        (r"^\d{4}-\d{2}-\d{2}", "YYYY-MM-DD"),
        (r"^\d{2}/\d{2}/\d{4}", "DD/MM/YYYY"),
        (r"^\d{2}-\d{2}-\d{4}", "DD-MM-YYYY o MM-DD-YYYY"),
        (r"^\d{8}$", "YYYYMMDD"),
        (r"\bde\b.*\bde\b", "DD de mes de YYYY"),
        (r"^\d{2}-\d{2}-\d{2}\s", "DD-MM-YY HH:MM:SS"),
    ]
    textos = valores.dropna().astype(str).str.strip()
    for patron, nombre in patrones:
        if textos.str.contains(patron, regex=True, case=False).any():
            encontrados.append(nombre)
    return encontrados


def corregir_fechas(df, log):
    """Convierte timestamp a YYYY-MM-DD HH:MM:SS y contabiliza fallos."""
    originales = df[COLUMNA_FECHA].copy()
    formatos = identificar_formatos_fecha(originales)
    traducidas = originales.apply(traducir_fecha_espanol)

    fechas = pd.to_datetime(
        traducidas,
        format="mixed",
        errors="coerce",
        dayfirst=True,
    )

    salida = fechas.dt.strftime("%Y-%m-%d %H:%M:%S")

    original_texto = originales.fillna("").astype(str).str.strip()
    salida_texto = salida.fillna("").astype(str).str.strip()

    cambiadas = int((original_texto != salida_texto).sum())
    n_nat = int(fechas.isna().sum())

    df[COLUMNA_FECHA] = salida

    log["formatos_fecha"] = {
        "n_fechas_corregidas": int(cambiadas),
        "formato_destino": "YYYY-MM-DD HH:MM:SS",
        "formatos_encontrados": formatos,
        "n_fechas_no_convertibles": n_nat,
    }
    return df


def corregir_telefonos(df, log):
    """Reconstruye teléfonos de 10 dígitos; los truncados quedan vacíos."""
    originales = df[COLUMNA_TELEFONO].copy()

    def normalizar_telefono(valor):
        if pd.isna(valor):
            return ""
        digitos = re.sub(r"\D", "", str(valor))
        if len(digitos) > 10:
            digitos = digitos[-10:]
        if len(digitos) < 10:
            return ""
        return f"{digitos[:2]}-{digitos[2:6]}-{digitos[6:10]}"

    corregidos = originales.apply(normalizar_telefono)
    original_texto = originales.fillna("").astype(str).str.strip()
    n_cambiados = int((original_texto != corregidos).sum())

    df[COLUMNA_TELEFONO] = corregidos
    df[COLUMNA_TELEFONO] = df[COLUMNA_TELEFONO].replace("", pd.NA)

    log["formatos_telefono"] = {
        "n_telefonos_corregidos": n_cambiados,
        "formato_destino": "XX-XXXX-XXXX",
        "formatos_encontrados": [
            "solo digitos", "con espacios", "+52 prefijo",
            "(XX) XXXX-XXXX", "truncado"
        ],
    }
    return df


def marcar_emails(df, log):
    """Agrega email_valido sin modificar ni intentar corregir los correos."""
    patron = r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"
    no_nulos = df[COLUMNA_EMAIL].notna()
    validos = df[COLUMNA_EMAIL].astype("string").str.match(patron, na=False)

    invalidos = int((no_nulos & ~validos).sum())
    df["email_valido"] = validos.astype(bool)

    log["emails"] = {
        "n_emails_invalidos_marcados": invalidos,
        "columna_agregada": "email_valido",
    }
    return df


def corregir_punto_decimal(df, log):
    """Divide entre 10 los valores por encima de media + 5 desviaciones."""
    detalles = {}
    for columna in COLUMNAS_NUMERICAS:
        serie = df[columna]
        media = serie.mean()
        desviacion = serie.std()  # desviación muestral de pandas

        if pd.isna(media) or pd.isna(desviacion):
            mascara = pd.Series(False, index=df.index)
        else:
            mascara = serie > (media + 5 * desviacion)

        n_corregidos = int(mascara.sum())
        df.loc[mascara, columna] = (df.loc[mascara, columna] / 10).round(2)

        detalles[columna] = {
            "n_puntos_decimales_corregidos": n_corregidos
        }

    log["_correccion_decimal"] = detalles
    return df


def eliminar_outliers(df, log):
    """Elimina filas fuera de media ± 3 desviaciones estándar."""
    mascaras = {}
    detalles = {}

    for columna in COLUMNAS_NUMERICAS:
        serie = df[columna]
        media = serie.mean()
        desviacion = serie.std()

        if pd.isna(media) or pd.isna(desviacion):
            fuera = pd.Series(False, index=df.index)
        else:
            inferior = media - 3 * desviacion
            superior = media + 3 * desviacion
            fuera = ((serie < inferior) | (serie > superior)).fillna(False)

        mascaras[columna] = fuera
        detalles[columna] = {
            "n_puntos_decimales_corregidos":
                log["_correccion_decimal"][columna]["n_puntos_decimales_corregidos"],
            "n_outliers_eliminados": int(fuera.sum()),
        }

    mascara_total = mascaras[NUMERICA_1] | mascaras[NUMERICA_2]
    n_filas_eliminadas = int(mascara_total.sum())
    df = df.loc[~mascara_total].copy().reset_index(drop=True)

    log["outliers"] = {
        "estrategia": "eliminar valores fuera de +-3 desviaciones estandar despues de corregir puntos decimales",
        "numerica_1": detalles[NUMERICA_1],
        "numerica_2": detalles[NUMERICA_2],
        "filas_unicas_eliminadas": n_filas_eliminadas,
    }
    log.pop("_correccion_decimal", None)
    return df


def tratar_faltantes(df, log):
    """Elimina filas con más de 3 nulos e imputa mediana y moda."""
    nulos_por_fila = df.isna().sum(axis=1)
    mascara_eliminar = nulos_por_fila > 3
    eliminadas = int(mascara_eliminar.sum())
    df = df.loc[~mascara_eliminar].copy().reset_index(drop=True)

    n_imputados = {}
    for columna in COLUMNAS_NUMERICAS:
        cantidad = int(df[columna].isna().sum())
        mediana = df[columna].median()
        if pd.notna(mediana):
            df[columna] = df[columna].fillna(mediana)
        n_imputados[columna] = cantidad

    n_cat = int(df[CATEGORICA].isna().sum())
    modas = df[CATEGORICA].mode(dropna=True)
    if not modas.empty:
        df[CATEGORICA] = df[CATEGORICA].fillna(modas.iloc[0])
    n_imputados[CATEGORICA] = n_cat

    log["valores_faltantes"] = {
        "estrategia": (
            "Eliminar filas con mas de 3 columnas vacias; imputar la mediana "
            "en las dos columnas numericas y la moda en la categorica."
        ),
        "filas_eliminadas_por_nulos": eliminadas,
        "valores_imputados_numerica_1": n_imputados[NUMERICA_1],
        "valores_imputados_numerica_2": n_imputados[NUMERICA_2],
        "valores_imputados_categorica": n_imputados[CATEGORICA],
    }
    return df


def agrupar_datos_limpios(df, log):
    """Calcula el promedio de tiempo de espera por especialidad."""
    promedios = df.groupby(CATEGORICA)[NUMERICA_1].mean().sort_values()
    if promedios.empty:
        agrupacion = {}
    else:
        agrupacion = {
            "promedio_numerica_1_por_categoria": {
                str(categoria): round(float(promedio), 2)
                for categoria, promedio in promedios.items()
            },
            "categoria_promedio_mas_alto": {
                "valor": str(promedios.idxmax()),
                "promedio": round(float(promedios.max()), 2),
            },
            "categoria_promedio_mas_bajo": {
                "valor": str(promedios.idxmin()),
                "promedio": round(float(promedios.min()), 2),
            },
        }
    log["agrupacion_datos_limpios"] = agrupacion


def limpiar_dataset(ruta):
    """Aplica los pasos de la P5 en el orden establecido por el profesor."""
    df = cargar_dataset(ruta)
    filas_entrada = len(df)

    log = {
        "archivo_entrada": Path(ruta).name,
        "archivo_salida": ARCHIVO_CSV_SALIDA.name,
        "pareja": PAREJA,
        "seed": SEED,
        "filas_entrada": int(filas_entrada),
    }

    # Orden obligatorio de la práctica.
    df = eliminar_duplicados(df, log)
    df = estandarizar_categorica(df, log)
    df = corregir_fechas(df, log)
    df = corregir_telefonos(df, log)
    df = marcar_emails(df, log)
    df = corregir_punto_decimal(df, log)
    df = eliminar_outliers(df, log)
    df = tratar_faltantes(df, log)

    agrupar_datos_limpios(df, log)

    log["filas_salida"] = int(len(df))
    log["filas_eliminadas_total"] = int(filas_entrada - len(df))

    # Comprobaciones de consistencia.
    for columna in COLUMNAS_NUMERICAS:
        if not pd.api.types.is_numeric_dtype(df[columna]):
            raise TypeError(f"La columna {columna} no quedó como numérica.")

    if df.duplicated().any():
        raise ValueError("Quedaron filas duplicadas después de la limpieza.")

    return df, log


def guardar_resultados(df, log):
    """Guarda el CSV limpio y la bitácora JSON."""
    DIRECTORIO_SALIDA.mkdir(parents=True, exist_ok=True)

    df.to_csv(ARCHIVO_CSV_SALIDA, index=False, encoding="utf-8")

    with open(ARCHIVO_LOG, "w", encoding="utf-8") as archivo:
        json.dump(log, archivo, indent=2, ensure_ascii=False)

    # Verifica que el CSV se pueda volver a leer y conserve su dimensión.
    verificacion = pd.read_csv(ARCHIVO_CSV_SALIDA)
    if verificacion.shape != df.shape:
        raise ValueError("La verificación del CSV no coincide con el DataFrame.")

    print("PRACTICA 5 TERMINADA")
    print(f"Filas de entrada: {log['filas_entrada']:,}")
    print(f"Filas de salida:  {log['filas_salida']:,}")
    print(f"Columnas:         {len(df.columns)}")
    print(f"CSV:              {ARCHIVO_CSV_SALIDA}")
    print(f"Bitácora:         {ARCHIVO_LOG}")
    print("\nResumen de eliminaciones:")
    print(f"  Duplicados: {log['duplicados']['n_eliminados']:,}")
    print(f"  Outliers (filas únicas): {log['outliers']['filas_unicas_eliminadas']:,}")
    print(f"  Filas por nulos: {log['valores_faltantes']['filas_eliminadas_por_nulos']:,}")


def main():
    if not ARCHIVO_ENTRADA.exists():
        raise FileNotFoundError(
            f"No se encontró el dataset: {ARCHIVO_ENTRADA}\n"
            "Verifica que el archivo original esté dentro de datos/."
        )

    df_limpio, bitacora = limpiar_dataset(ARCHIVO_ENTRADA)
    guardar_resultados(df_limpio, bitacora)


if __name__ == "__main__":
    main()
