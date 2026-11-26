import pandas as pd
from openpyxl.utils import get_column_letter

def generar_excel(df_resumen: pd.DataFrame, df_detalle: pd.DataFrame, ruta_salida: str = "output/proyeccion_msi.xlsx"):
    with pd.ExcelWriter(ruta_salida, engine="openpyxl") as writer:
        df_resumen.to_excel(writer, sheet_name="Resumen por Mes", index=False)
        df_detalle.to_excel(writer, sheet_name="Detalle de Compras", index=False)

        for nombre_hoja, df in [("Resumen por Mes", df_resumen), ("Detalle de Compras", df_detalle)]:
            ws = writer.sheets[nombre_hoja]
            ultima_fila = len(df) + 1
            fila_total = ultima_fila + 1
            ws.cell(row=fila_total, column=1, value="TOTAL A PAGAR")

            col_inicio_dinero = 2 if nombre_hoja == "Resumen por Mes" else 6
            for col_idx in range(col_inicio_dinero, len(df.columns) + 1):
                letra = get_column_letter(col_idx)
                celda_total = ws.cell(row=fila_total, column=col_idx)
                celda_total.value = f"=SUM({letra}2:{letra}{ultima_fila})"
                celda_total.number_format = "$#,##0.00"

                for fila in range(2, ultima_fila + 1):
                    ws.cell(row=fila, column=col_idx).number_format = "$#,##0.00"

            for col in ws.columns:
                max_len = max(len(str(cell.value or "")) for cell in col)
                ws.column_dimensions[col[0].column_letter].width = max_len + 4