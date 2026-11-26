import re
import pdfplumber

def extraer_msi_rappi(ruta_pdf: str) -> list[dict]:
    compras = []
    texto_msi = ""
    en_seccion_msi = False

    with pdfplumber.open(ruta_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text(layout=True) or ""
            for linea in texto.splitlines():
                if "COMPRAS Y CARGOS DIFERIDOS A MESES SIN INTERESES" in linea:
                    en_seccion_msi = True
                    continue
                if "CARGOS, ABONOS Y COMPRAS REGULARES" in linea:
                    en_seccion_msi = False
                    break
                if en_seccion_msi:
                    texto_msi += " " + linea.strip()

    texto_limpio = re.sub(r"\s+", " ", texto_msi)

    # Captura fechas completas (2025-12-18) y fechas partidas (2026-05- ... 0.00% 06)
    patron = re.compile(
        r"(\d{4}-\d{2}-(?:\d{2})?)\s+(.+?)\s+\$([\d,]+\.\d{2})\s+\$([\d,]+\.\d{2})\s+\$([\d,]+\.\d{2})\s+(\d+)\s+de\s+(\d+)\s+[\d.]+%(?:\s+(\d{2})\b)?"
    )

    for match in patron.finditer(texto_limpio):
        fecha = match.group(1) + (match.group(8) or "")
        comercio = re.sub(r";\s*RFC:.*$", "", match.group(2)).strip()
        mes_actual = int(match.group(6))
        total_meses = int(match.group(7))

        if total_meses > 1:
            compras.append({
                "banco": "RappiCard",
                "fecha": fecha,
                "comercio": comercio,
                "monto_original": float(match.group(3).replace(",", "")),
                "saldo_pendiente": float(match.group(4).replace(",", "")),
                "monto_mensual": float(match.group(5).replace(",", "")),
                "mes_actual": mes_actual,
                "total_meses": total_meses,
            })

    return compras