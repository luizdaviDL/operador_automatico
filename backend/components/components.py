import base64
import fitz
import re
import pandas as pd
import unicodedata
from itertools import groupby


# 🔥 Regex compilado uma única vez (mais rápido em grandes volumes)
REGEX = {
    "Boarding": re.compile(r'Embarque\s+(\d+)')
}

def to_treatDecimal(valor):
    if not valor:
        return ""
        
    if "," in valor:
        parte_inteira, parte_decimal = valor.split(",")
        return f"{parte_inteira},{parte_decimal[:2]}"
    
    return valor

def decodePDF(value, string, filename):
    try:
        pdf_data = base64.b64decode(value['data'])
        doc = fitz.open(stream=pdf_data, filetype="pdf")
        text = "\n".join(page.get_text() for page in doc)

        if string in text:
            return {
                "finded": True,
                "filename": filename,  # ← Nome do arquivo
                "filepath": f"/caminho/completo/{filename}"  # ← Endereço
            }
        else:
            return {"finded": False}

    except Exception as e:
        return {"erro": str(e)}
    
    
    
def group_by_client(records):
    """
    Group dynamically by relevant client name.
    """

    if not records:
        return pd.DataFrame()

    # Create dynamic key
    for record in records:
        record["_CLIENT_KEY"] = normalize_client_name(
            record.get("CLIENT", "")
        )

    # Sort by dynamic key
    records_sorted = sorted(
        records,
        key=lambda x: x["_CLIENT_KEY"]
    )

    grouped_data = []

    for key, items in groupby(
        records_sorted,
        key=lambda x: x["_CLIENT_KEY"]
    ):
        for item in items:
            grouped_data.append(item)

    # Remove helper column
    for item in grouped_data:
        del item["_CLIENT_KEY"]

    return pd.DataFrame(grouped_data)
    




STOPWORDS = {
    "supermercado",
    "supermercados",
    "mercado",
    "mercados",
    "ltda",
    "lt",
    "sa",
    "s",
    "comercio",
    "industria",
    "e",
    "do",
    "da",
    "dos",
    "das",
    "super",
}


def normalize_client_name(name):
    if not name:
        return ""

    # Remove accents
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))

    # Lowercase
    name = name.lower()

    # Remove punctuation
    name = re.sub(r"[^\w\s]", " ", name)

    # Split words
    words = name.split()

    # Remove stopwords
    filtered_words = [
        word for word in words
        if word not in STOPWORDS
    ]

    # If nothing remains, fallback to original cleaned name
    if not filtered_words:
        return name.strip()

    # Use first relevant word as grouping key
    return filtered_words[0]
    
def adding_columns(dataframe, invoice, arrival):
    """
    Add business columns and position them correctly.
    """

    if dataframe.empty:
        return dataframe

    # -------------------------
    # Fixed Columns
    # -------------------------
    dataframe["FATURAMENTO"] = invoice
    dataframe["CHEGADA"] = arrival
    dataframe["ENTREGA"] = ""

    # After CIDADE
    dataframe["Caixas"] = ""
    dataframe["Peso Liq"] = ""

    # After Preço Bruto
    dataframe["Preço Liq"] = ""
    dataframe["STATUS"] = "PARADO NO CD"
    dataframe["OBSERVAÇÕES"] = f"CARRETA DO DIA {arrival}"

    cols = list(dataframe.columns)

    # -------------------------
    # Insert after CIDADE
    # -------------------------
    if "CIDADE" in cols:
        idx_cidade = cols.index("CIDADE") + 1
        for col in ["Caixas", "Peso Liq"]:
            cols.remove(col)
        cols[idx_cidade:idx_cidade] = ["Caixas", "Peso Liq"]

    # -------------------------
    # Insert after Preço Bruto
    # -------------------------
    if "Preço Bruto" in cols:
        idx_preco = cols.index("Preço Bruto") + 1
        for col in ["Preço Liq", "STATUS", "OBSERVAÇÕES"]:
            cols.remove(col)
        cols[idx_preco:idx_preco] = [
            "Preço Liq",
            "STATUS",
            "OBSERVAÇÕES"
        ]

    # -------------------------
    # Move priority columns to beginning
    # -------------------------
    priority = ["FATURAMENTO", "CHEGADA", "ENTREGA"]

    for col in priority:
        cols.remove(col)

    final_order = priority + cols

    dataframe = dataframe[final_order]

    return dataframe
        