import fitz  # PyMuPDF
import base64
import io

def decodePDF(value):
    try:
        pdf_data = base64.b64decode(value)
        pdf_file = io.BytesIO(pdf_data)  # Cria um objeto BytesIO a partir dos dados decodificados
        doc = fitz.open(stream=pdf_file.read(), filetype="pdf")

        texto = ""
        for page in doc:
            texto += page.get_text()

        return texto
     
    except Exception as e:
        return [None, e.args]