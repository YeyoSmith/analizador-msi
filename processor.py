from datetime import date
from dateutil.relativedelta import relativedelta
import pandas as pd

MESES_ES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]

def proyectar_pagos(compras: list[dict], fecha_corte_base: date = date(2026, 11, 1)) -> tuple[pd.DataFrame, pd.DataFrame]:
    if not compras:
        return pd.DataFrame(), pd.DataFrame()

    max_restantes = max(c["total_meses"] - c["mes_actual"] for c in compras)
    columnas_meses = []
    for i in range(max_restantes + 1):
        f = fecha_corte_base + relativedelta(months=i)
        columnas_meses.append(f"{MESES_ES[f.month - 1]} {f.year}")

    filas = []
    for c in compras:
        restantes = c["total_meses"] - c["mes_actual"]
        fila = {
            "Banco": c["banco"],
            "Fecha Compra": c["fecha"],
            "Comercio": c["comercio"],
            "Progreso": f"{c['mes_actual']} de {c['total_meses']}",
            "Meses Restantes": restantes,
            "Saldo Pendiente": c["saldo_pendiente"],
            "Pago Mensual": c["monto_mensual"],
        }
        for idx, col_mes in enumerate(columnas_meses):
            fila[col_mes] = c["monto_mensual"] if idx <= restantes else 0.0
        filas.append(fila)

    df_detalle = pd.DataFrame(filas)
    df_resumen = df_detalle.groupby("Banco")[columnas_meses].sum().reset_index()

    return df_resumen, df_detalle