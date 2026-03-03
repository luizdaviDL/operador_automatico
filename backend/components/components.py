import base64
import fitz
import re
import pandas as pd
from itertools import groupby

# 🔥 Regex compilado uma única vez (mais rápido em grandes volumes)
REGEX = {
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

def to_treatDecimal(valor):
    if not valor:
        return ""
        
    if "," in valor:
        parte_inteira, parte_decimal = valor.split(",")
        return f"{parte_inteira},{parte_decimal[:2]}"
    
    return valor

def decodePDF(value):
    try:
        pdf_data = base64.b64decode(value)

        # 🔥 Mais eficiente que usar BytesIO + read()
        doc = fitz.open(stream=pdf_data, filetype="pdf")

        # 🔥 join é O(n) (evita O(n²) do +=)
        texto = "\n".join(page.get_text() for page in doc)

        dados = {}

        for campo, pattern in REGEX.items():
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
    
    
    
def group_by_client(records):
        """
        Sort records alphabetically by CLIENT
        and group them together.
        """

        if not records:
            return pd.DataFrame()

        # O(n log n)
        records_sorted = sorted(
            records,
            key=lambda x: x.get("CLIENT", "").lower()
        )

        # O(n)
        grouped_data = []

        for client, items in groupby(
            records_sorted,
            key=lambda x: x.get("CLIENT", "").lower()
        ):
            for item in items:
                grouped_data.append(item)

        df = pd.DataFrame(grouped_data)

        return df
    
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
        