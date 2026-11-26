import os
from datetime import date
from dotenv import load_dotenv
from extractors.bbva import extraer_msi_bbva
from extractors.nu import extraer_msi_nu
from extractors.rappi import extraer_msi_rappi
from processor import proyectar_pagos
from exporter import generar_excel

load_dotenv()

def main():
    compras = []
    if os.path.exists("estados_cuenta/bbva.pdf"):
        compras.extend(extraer_msi_bbva("estados_cuenta/bbva.pdf", os.getenv("BBVA_PASSWORD")))
    if os.path.exists("estados_cuenta/nu.pdf"):
        compras.extend(extraer_msi_nu("estados_cuenta/nu.pdf"))
    if os.path.exists("estados_cuenta/rappi.pdf"):
        compras.extend(extraer_msi_rappi("estados_cuenta/rappi.pdf"))

    print(f"Compras a MSI detectadas: {len(compras)}")
    df_resumen, df_detalle = proyectar_pagos(compras, fecha_corte_base=date(2026, 11, 1))
    generar_excel(df_resumen, df_detalle)
    print("✅ Archivo generado en: output/proyeccion_msi.xlsx")

if __name__ == "__main__":
    main()