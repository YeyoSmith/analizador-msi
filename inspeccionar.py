import os
import pdfplumber
from dotenv import load_dotenv

load_dotenv()

def volcar_texto_pdf(nombre_archivo: str, password: str | None = None):
    ruta_pdf = os.path.join("estados_cuenta", nombre_archivo)
    if not os.path.exists(ruta_pdf):
        print(f"⚠️ No se encontró: {ruta_pdf}")
        return

    ruta_salida = os.path.join("output", f"debug_{nombre_archivo}.txt")
    
    # pdfplumber acepta password directamente
    with pdfplumber.open(ruta_pdf, password=password or "") as pdf:
        with open(ruta_salida, "w", encoding="utf-8") as f:
            for i, pagina in enumerate(pdf.pages, start=1):
                f.write(f"================ PÁGINA {i} ================\n")
                # layout=True intenta respetar las columnas visuales del PDF
                f.write(pagina.extract_text(layout=True) or "")
                f.write("\n\n")
                
    print(f"✅ Listo: revisa {ruta_salida}")

if __name__ == "__main__":
    volcar_texto_pdf("bbva.pdf")
    volcar_texto_pdf("nu.pdf")
    volcar_texto_pdf("rappi.pdf")