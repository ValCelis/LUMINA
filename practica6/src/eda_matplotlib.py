"""
Practica 6 - Analisis exploratorio y visualizacion con Matplotlib.
Tema: citas_medicas | Pareja: Valeria Celis y Mariana Carrillo | Seed: 21

Ejecutar despues de la Practica 5:
    python practica6/src/eda_matplotlib.py
"""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # El script guarda figuras; no abre ventanas.
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


RAIZ = Path(__file__).resolve().parents[2]
ARCHIVO_ENTRADA = (
    RAIZ / "practica5" / "resultados" / "citas_medicas-limpio.csv"
)
DIRECTORIO_SALIDA = RAIZ / "practica6" / "resultados"
ARCHIVO_JSON = DIRECTORIO_SALIDA / "eda_estadisticas.json"

PAREJA = "Valeria Celis y Mariana Carrillo"
SEED = 21

CATEGORICA = "especialidad"
NUMERICA_1 = "tiempo_espera_min"
NUMERICA_2 = "edad_paciente"
COLUMNA_TEXTO = "diagnostico_breve"
COLUMNA_FECHA = "timestamp"

DIAS_ES = {
    0: "lunes",
    1: "martes",
    2: "miercoles",
    3: "jueves",
    4: "viernes",
    5: "sabado",
    6: "domingo",
}


def cargar_dataset(ruta):
    """Lee el CSV limpio y convierte timestamp a datetime."""
    df = pd.read_csv(ruta, low_memory=False)

    requeridas = {
        CATEGORICA, NUMERICA_1, NUMERICA_2,
        COLUMNA_TEXTO, COLUMNA_FECHA
    }
    faltantes = requeridas.difference(df.columns)
    if faltantes:
        raise ValueError(f"Faltan columnas requeridas: {sorted(faltantes)}")

    for columna in [NUMERICA_1, NUMERICA_2]:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    df[COLUMNA_FECHA] = pd.to_datetime(
        df[COLUMNA_FECHA], format="mixed", errors="coerce"
    )
    # Los timestamps vacios que quedaron en P5 se conservan como NaT.
    # No se inventan fechas: los analisis temporales usan solo fechas validas.
    return df


def generar_variables_derivadas(df):
    """Extrae mes, día de semana, hora y longitud del texto."""
    df = df.copy()
    df["mes"] = df[COLUMNA_FECHA].dt.month
    df["dia_semana"] = df[COLUMNA_FECHA].dt.day_of_week
    df["hora"] = df[COLUMNA_FECHA].dt.hour
    df["longitud_texto"] = df[COLUMNA_TEXTO].fillna("").astype(str).str.len()

    # Verificar rangos solo en filas con timestamp valido.
    # Las fechas ausentes producen NaN en las variables temporales derivadas.
    fechas_validas = df[COLUMNA_FECHA].notna()
    if not df.loc[fechas_validas, "mes"].between(1, 12).all():
        raise ValueError("El mes debe estar entre 1 y 12.")
    if not df.loc[fechas_validas, "dia_semana"].between(0, 6).all():
        raise ValueError("El día de semana debe estar entre 0 y 6.")
    if not df.loc[fechas_validas, "hora"].between(0, 23).all():
        raise ValueError("La hora debe estar entre 0 y 23.")

    return df


def interpretar_correlacion(r):
    """Clasifica la fuerza y el signo del coeficiente de Pearson."""
    if pd.isna(r):
        return "no calculable"

    magnitud = abs(r)
    if magnitud < 0.3:
        fuerza = "debil"
    elif magnitud <= 0.7:
        fuerza = "moderada"
    else:
        fuerza = "fuerte"

    signo = "positiva" if r >= 0 else "negativa"
    return f"{fuerza} {signo}"


def estadisticas_columna(serie):
    """Calcula descriptivos y outliers por IQR para una columna."""
    serie = serie.dropna()
    q1 = serie.quantile(0.25)
    q3 = serie.quantile(0.75)
    iqr = q3 - q1
    inferior = q1 - 1.5 * iqr
    superior = q3 + 1.5 * iqr
    fuera = (serie < inferior) | (serie > superior)

    return {
        "columna": serie.name,
        "media": round(float(serie.mean()), 2),
        "desviacion_estandar": round(float(serie.std()), 2),
        "minimo": round(float(serie.min()), 2),
        "percentil_25": round(float(q1), 2),
        "mediana": round(float(serie.median()), 2),
        "percentil_75": round(float(q3), 2),
        "maximo": round(float(serie.max()), 2),
        "sesgo": round(float(serie.skew()), 2),
    }, {
        "Q1": round(float(q1), 2),
        "Q3": round(float(q3), 2),
        "IQR": round(float(iqr), 2),
        "limite_inferior": round(float(inferior), 2),
        "limite_superior": round(float(superior), 2),
        "n_outliers": int(fuera.sum()),
        "porcentaje": round(float(fuera.mean() * 100), 2),
    }


def tabla_tendencia(df, columna_tiempo):
    """Devuelve conteo y promedio para cada grupo temporal."""
    return df.groupby(columna_tiempo)[NUMERICA_1].agg(["count", "mean"])


def construir_reporte(df):
    """Construye el JSON solicitado en la Práctica 6."""
    stats_1, iqr_1 = estadisticas_columna(df[NUMERICA_1])
    stats_2, iqr_2 = estadisticas_columna(df[NUMERICA_2])

    pearson = df[NUMERICA_1].corr(df[NUMERICA_2])
    por_mes = tabla_tendencia(df, "mes")
    por_dia = tabla_tendencia(df, "dia_semana")
    por_hora = tabla_tendencia(df, "hora")

    dias_promedio = {
        DIAS_ES[int(dia)]: round(float(fila["mean"]), 2)
        for dia, fila in por_dia.iterrows()
    }

    reporte = {
        "archivo": ARCHIVO_ENTRADA.name,
        "pareja": PAREJA,
        "seed": SEED,
        "n_filas": int(len(df)),
        "timestamps_ausentes": int(df[COLUMNA_FECHA].isna().sum()),
        "filas_con_timestamp_valido": int(df[COLUMNA_FECHA].notna().sum()),
        "estadisticas_numerica_1": stats_1,
        "estadisticas_numerica_2": stats_2,
        "outliers_iqr": {
            "numerica_1": iqr_1,
            "numerica_2": iqr_2,
        },
        "correlacion": {
            "columnas": [NUMERICA_1, NUMERICA_2],
            "coeficiente_pearson": (
                round(float(pearson), 2) if pd.notna(pearson) else None
            ),
            "interpretacion": interpretar_correlacion(pearson),
        },
        "tendencia_temporal": {
            "promedio_por_mes": {
                str(int(mes)): round(float(fila["mean"]), 2)
                for mes, fila in por_mes.iterrows()
            },
            "mes_pico": int(por_mes["mean"].idxmax()),
            "promedio_por_dia_semana": dias_promedio,
            "dia_pico": DIAS_ES[int(por_dia["mean"].idxmax())],
            "promedio_por_hora": {
                str(int(hora)): round(float(fila["mean"]), 2)
                for hora, fila in por_hora.iterrows()
            },
            "hora_pico": int(por_hora["mean"].idxmax()),
        },
        "variables_derivadas": {
            "hora_extraida_de": COLUMNA_FECHA,
            "dia_semana_extraido_de": COLUMNA_FECHA,
            "mes_extraido_de": COLUMNA_FECHA,
            "longitud_texto_de": COLUMNA_TEXTO,
        },
    }

    return reporte, por_mes, por_dia, por_hora


def guardar_json(reporte):
    """Guarda y vuelve a leer el JSON para verificar su validez."""
    DIRECTORIO_SALIDA.mkdir(parents=True, exist_ok=True)

    with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, indent=2, ensure_ascii=False)

    with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
        verificacion = json.load(archivo)

    if verificacion["n_filas"] != reporte["n_filas"]:
        raise ValueError("La verificación del JSON no coincide.")


def graficar_histograma(df):
    """Figura 1: distribución de tiempo de espera y línea de la media."""
    valores = df[NUMERICA_1].dropna()
    media = valores.mean()

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(valores, bins=30, edgecolor="white", alpha=0.85)
    ax.axvline(
        media, linestyle="--", linewidth=2,
        label=f"Media = {media:.2f} min"
    )
    ax.set_title(
        f"Distribución del tiempo de espera (n={len(valores):,})"
    )
    ax.set_xlabel("Tiempo de espera (minutos)")
    ax.set_ylabel("Número de pacientes")
    ax.legend()
    ax.grid(alpha=0.3)

    ruta = DIRECTORIO_SALIDA / "fig1_histograma.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return ruta


def graficar_boxplot(df):
    """Figura 2: tiempo de espera por especialidad, ordenado por mediana."""
    conteos = df[CATEGORICA].value_counts()
    categorias = conteos.index.tolist()

    if len(categorias) > 10:
        categorias = categorias[:10]
        titulo_extra = " (10 especialidades con mayor volumen)"
    else:
        titulo_extra = ""

    grupos = df[df[CATEGORICA].isin(categorias)].groupby(CATEGORICA)[NUMERICA_1]
    orden = grupos.median().sort_values().index.tolist()
    datos = [grupos.get_group(categoria).dropna().values for categoria in orden]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.boxplot(datos, tick_labels=orden)
    ax.set_title(f"Tiempo de espera por especialidad{titulo_extra}")
    ax.set_xlabel("Especialidad médica")
    ax.set_ylabel("Tiempo de espera (minutos)")
    ax.tick_params(axis="x", rotation=30)
    ax.grid(alpha=0.3, axis="y")

    ruta = DIRECTORIO_SALIDA / "fig2_boxplot.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return ruta


def graficar_tendencia(por_mes, por_hora):
    """Figura 3: promedio de tiempo de espera por mes y por hora."""
    fig, axes = plt.subplots(2, 1, figsize=(10, 7))

    axes[0].plot(
        por_mes.index, por_mes["mean"],
        marker="o", linewidth=2
    )
    axes[0].set_title("Tiempo de espera promedio por mes")
    axes[0].set_xlabel("Mes")
    axes[0].set_ylabel("Tiempo de espera promedio (minutos)")
    axes[0].set_xticks(range(1, 13))
    axes[0].grid(alpha=0.3)

    axes[1].plot(
        por_hora.index, por_hora["mean"],
        marker="o", linewidth=2
    )
    axes[1].set_title("Tiempo de espera promedio por hora del día")
    axes[1].set_xlabel("Hora del día")
    axes[1].set_ylabel("Tiempo de espera promedio (minutos)")
    axes[1].set_xticks(range(0, 24))
    axes[1].grid(alpha=0.3)

    fig.tight_layout()
    ruta = DIRECTORIO_SALIDA / "fig3_tendencia.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return ruta


def graficar_correlacion(df, pearson):
    """Figura 4: scatter de edad contra tiempo de espera."""
    fig, ax = plt.subplots(figsize=(10, 6))

    # Un scatter por especialidad para observar si hay grupos separados.
    categorias = sorted(df[CATEGORICA].dropna().unique())
    for categoria in categorias:
        grupo = df[df[CATEGORICA] == categoria]
        ax.scatter(
            grupo[NUMERICA_2],
            grupo[NUMERICA_1],
            s=8,
            alpha=0.25,
            label=str(categoria),
        )

    valor_r = f"{pearson:.3f}" if pd.notna(pearson) else "no calculable"
    ax.set_title(
        f"Edad del paciente vs. tiempo de espera (Pearson r = {valor_r})"
    )
    ax.set_xlabel("Edad del paciente (años)")
    ax.set_ylabel("Tiempo de espera (minutos)")
    ax.grid(alpha=0.3)
    ax.legend(title="Especialidad", fontsize=7, loc="best")

    ruta = DIRECTORIO_SALIDA / "fig4_correlacion.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return ruta


def imprimir_correlacion_por_categoria(df):
    """Muestra Pearson dentro de cada especialidad para apoyar la interpretación."""
    print("\nCorrelación de Pearson dentro de cada especialidad:")
    for categoria, grupo in df.groupby(CATEGORICA):
        n = int(grupo[[NUMERICA_1, NUMERICA_2]].dropna().shape[0])
        r = grupo[NUMERICA_1].corr(grupo[NUMERICA_2])
        valor = f"{r:.3f}" if pd.notna(r) else "no calculable"
        print(f"  {categoria}: r={valor} (n={n:,})")


def verificar_figuras(rutas):
    """Comprueba que los cuatro PNG existen, pesan más de 20 KB y se leen."""
    for ruta in rutas:
        if not ruta.exists():
            raise FileNotFoundError(f"No se generó la figura: {ruta}")
        if ruta.stat().st_size <= 20 * 1024:
            raise ValueError(
                f"La figura pesa 20 KB o menos; revisa su contenido: {ruta.name}"
            )
        imagen = plt.imread(ruta)
        if imagen.size == 0:
            raise ValueError(f"La figura no se pudo leer: {ruta.name}")


def main():
    if not ARCHIVO_ENTRADA.exists():
        raise FileNotFoundError(
            f"No se encontró {ARCHIVO_ENTRADA}. Primero ejecuta la Práctica 5."
        )

    DIRECTORIO_SALIDA.mkdir(parents=True, exist_ok=True)

    df = cargar_dataset(ARCHIVO_ENTRADA)
    df = generar_variables_derivadas(df)

    reporte, por_mes, por_dia, por_hora = construir_reporte(df)
    guardar_json(reporte)

    pearson = df[NUMERICA_1].corr(df[NUMERICA_2])

    rutas = [
        graficar_histograma(df),
        graficar_boxplot(df),
        graficar_tendencia(por_mes, por_hora),
        graficar_correlacion(df, pearson),
    ]
    verificar_figuras(rutas)
    imprimir_correlacion_por_categoria(df)

    print("\nPRACTICA 6 TERMINADA")
    print(f"Filas analizadas: {len(df):,}")
    print(f"Timestamps ausentes: {df[COLUMNA_FECHA].isna().sum():,}")
    print(f"Filas con fecha valida: {df[COLUMNA_FECHA].notna().sum():,}")
    print(f"Pearson global: {pearson:.3f}")
    print(f"JSON: {ARCHIVO_JSON}")
    print("\nFiguras generadas:")
    for ruta in rutas:
        print(f"  {ruta.name}: {ruta.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
