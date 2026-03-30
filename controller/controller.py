from backend.components.components import decodePDF,decodePDFToNfe,fitzDecode,extract_product
from backend.components.save_function import save_pdf

from backend.components.save_function import save_dataframe_to_excel
from backend.components.components import group_by_client, adding_columns
import pandas as pd


class Controller:
    
    def shearch_by_guide(self, inputPdfs, products):
        text = fitzDecode(inputPdfs)
        df = extract_product(text)
        # 🔹 garante que a coluna Código é string
        df['Código'] = df['Código'].astype(str).str.strip()

        user_productsInpt = [p.strip() for p in products.split('\n') if p.strip()]

        df_filter = df[df['Código'].isin(user_productsInpt)]

        lotes = df_filter['Lote'].tolist()
        
        # 🔹 adiciona ano (ex: 2026)
        lotes_com_ano = [f"{data}/2026" for data in lotes]

        # 🔹 converte para datetime
        df = pd.DataFrame({
            'Lote': pd.to_datetime(lotes_com_ano, format='%d/%m/%Y')
        })

        # 🔹 salva no Excel
        save_dataframe_to_excel(df)
    
    def treating_nfe_piso(self, inputPdfs, invoiceInput, arrivalInput):
        """
        Process a list of PDF base64 inputs, decode them,
        and return a grouped DataFrame by client name.
        """

        decoded_records = []
        
        # O(n)
        for pdf in inputPdfs:
            decoded_data = decodePDFToNfe(pdf['data'])
            if "error" not in decoded_data:
                decoded_records.append(decoded_data)
                
        groupValues = group_by_client(decoded_records)
        addingColumns = adding_columns(groupValues, invoiceInput, arrivalInput)
        save_dataframe_to_excel(addingColumns)
                
        return {
                "finded": True                    
        }
                


        
        
        
    def treating_data(self, inputPdfs, tripInput):

        for pdf in inputPdfs:

            decoded_data = decodePDF(pdf['data'], tripInput, pdf['name'])

            if decoded_data.get("finded"):
                save_pdf(decoded_data)
                return decoded_data

        return {"finded": False}
    
    def shearch_by_note(self, inputPdfs, valueInput):
        
        
        for pdf in inputPdfs:

            decoded_data = decodePDF(pdf['data'], valueInput,pdf['name'])

            if decoded_data.get("finded"):
                save_pdf(decoded_data)
                return decoded_data

     
        return {"finded": False}
    
    
    def shearch_by_tripNumer(self, inputPdfs, valueInput):
        
        
        for pdf in inputPdfs:

            decoded_data = decodePDF(pdf['data'], valueInput,pdf['name'])

            if decoded_data.get("finded"):
                save_pdf(decoded_data)
                return decoded_data

     
        return {"finded": False}
    





