from backend.components.components import decodePDF,decodePDFToNfe
from backend.components.save_function import save_pdf

from backend.components.save_function import save_dataframe_to_excel
from backend.components.components import group_by_client, adding_columns


class Controller:
    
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
    





