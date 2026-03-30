import base64
import fitz
import re
import pandas as pd
import unicodedata
from itertools import groupby

REGEXNFE = {
    "EMBARQUE": re.compile(r'NR EMB:\s*(\d+)'),
    "VIAGEM": re.compile(r'Viagem NR\s*(\d+)'),
    "NOTA FISCAL": re.compile(r'\n(\d+)-20'),
    "COD CLIENTE": re.compile(r'Cod Cliente\s*(\d+)'),
    "CLIENTE": re.compile(r'NOME/RAZÃO SOCIAL\s*(.+)'),
    "ENDEREÇO": re.compile(r'ENDEREÇO\s*(.+)'),
    "BAIRRO": re.compile(r'BAIRRO/DISTRITO\s*(.+)'),
    "CIDADE": re.compile(r'MUNICÍPIO\s*(.+)'),
    "Peso Bruto": re.compile(
        r'PESO BRUTO[\s\S]*?(\d{1,3}(?:\.\d{3})*,\d+)\s*KG'
    )
}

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

def fitzDecode(value):
    try:
        pdf_data = base64.b64decode(value['data'])
        doc = fitz.open(stream=pdf_data, filetype="pdf")
        text = "\n".join(page.get_text() for page in doc)
        return text
    except Exception as e:
        return {"erro": str(e)}

def decodePDF(value, input, filename):
    try:
        
        text = fitzDecode(value)

        if input in text:
            return {
                "finded": True,
                "filename": filename,  # ← Nome do arquivo
                "data": value['data']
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
        
def decodePDFToNfe(value):
    try:
        pdf_data = base64.b64decode(value)

        # 🔥 Mais eficiente que usar BytesIO + read()
        doc = fitz.open(stream=pdf_data, filetype="pdf")

        # 🔥 join é O(n) (evita O(n²) do +=)
        texto = "\n".join(page.get_text() for page in doc)

        dados = {}

        for campo, pattern in REGEXNFE.items():
            match = pattern.search(texto)

            if match:
                valor = match.group(1).strip()

                # 🔥 Ajusta apenas o Peso Bruto
                if campo == "Peso Bruto":
                    valor = to_treatDecimal(valor)

                dados[campo] = valor
            else:
                dados[campo] = ""

        return dados

    except Exception as e:
        return {"erro": str(e)}
    


def extract_product(text):

    if isinstance(text, str):
        lines = text.split('\n')

    dataRes = []
    i = 0

    while i < len(lines):

        # 🔹 acha início de tabela
        if lines[i].strip() == 'Ord':
            i += 9  # pula cabeçalho

            while i + 5 < len(lines):

                ord_ = lines[i].strip()

                # 🔥 se não for número, NÃO PARA — só pula
                if not ord_.isdigit():
                    i += 1
                    continue

                codigo = lines[i+1].strip()
                descricao = lines[i+2].strip()
                pal = lines[i+3].strip()
                lote = lines[i+4].strip()
                caix = lines[i+5].strip()

                dataRes.append({
                    "Ord": ord_,
                    "Código": codigo,
                    "Descrição": descricao,
                    "Pal": pal,
                    "Lote": lote,
                    "Caix": caix
                })

                i += 6  # próximo produto

        else:
            i += 1

    return pd.DataFrame(dataRes)