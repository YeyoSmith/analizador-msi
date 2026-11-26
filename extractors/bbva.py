import re
import pdfplumber

def extraer_msi_bbva(ruta_pdf: str, password: str | None = None) -> list[dict]:
    compras = []
    en_seccion_msi = False
    patron = re.compile(
        r"(\d{2}-[a-z]{3}-\d{4})\s+(.+?)\s+\$([\d,]+\.\d{2})\s+\$([\d,]+\.\d{2})\s+\$([\d,]+\.\d{2})\s+(\d+)\s+de\s+(\d+)",
        re.IGNORECASE
    )

    with pdfplumber.open(ruta_pdf, password=password or "") as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text(layout=True) or ""
            for linea in texto.splitlines():
                if "COMPRAS Y CARGOS DIFERIDOS A MESES SIN INTERESES" in linea:
                    en_seccion_msi = True
                    continue
                if "CARGOS,COMPRAS Y ABONOS REGULARES" in linea or "CARGOS, COMPRAS Y ABONOS REGULARES" in linea:
                    en_seccion_msi = False
                    break

                if en_seccion_msi:
                    match = patron.search(linea)
                    if match:
                        mes_actual = int(match.group(6))
                        total_meses = int(match.group(7))
                        if total_meses > 1:
                            compras.append({
                                "banco": "BBVA",
                                "fecha": match.group(1),
                                "comercio": re.sub(r"\s+", " ", match.group(2)).strip(),
                                "monto_original": float(match.group(3).replace(",", "")),
                                "saldo_pendiente": float(match.group(4).replace(",", "")),
                                "monto_mensual": float(match.group(5).replace(",", "")),
                                "mes_actual": mes_actual,
                                "total_meses": total_meses,
                            })
    return compras