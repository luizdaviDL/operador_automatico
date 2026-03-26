import pandas as pd
import tkinter as tk
from tkinter import filedialog
import base64
from tkinter import Tk, filedialog
import shutil

def save_dataframe_to_excel(dataframe):
    """
    Open a save dialog window and allow the user
    to choose where to save the Excel file.
    """

    if dataframe.empty:
        print("DataFrame is empty. Nothing to save.")
        return None

    # Hide main tkinter window
    root = tk.Tk()
    root.withdraw()

    # Open save dialog
    file_path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel files", "*.xlsx")],
        title="Save Excel File"
    )

    if not file_path:
        print("Save cancelled.")
        return None

    # Save file
    dataframe.to_excel(file_path, index=False)

    print(f"File saved successfully at: {file_path}")
    return file_path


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