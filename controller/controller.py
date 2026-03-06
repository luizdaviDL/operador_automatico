from backend.components.components import decodePDF
import base64
from tkinter import Tk, filedialog
import shutil


class Controller:
    def treating_data(self, inputPdfs, tripInput):

        for pdf in inputPdfs:

            decoded_data = decodePDF(pdf['data'], tripInput, pdf['name'])

            if decoded_data.get("finded"):
                save_pdf(decoded_data)
                return decoded_data

        return {"finded": False}




def save_pdf(decoded_data):

    if not decoded_data.get("finded"):
        return

    filename = decoded_data["filename"]
    pdf_base64 = decoded_data["data"]

    root = Tk()
    root.withdraw()

    save_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        initialfile=filename,
        filetypes=[("PDF files", "*.pdf")]
    )

    if not save_path:
        return

    pdf_bytes = base64.b64decode(pdf_base64)

    with open(save_path, "wb") as f:
        f.write(pdf_bytes)
