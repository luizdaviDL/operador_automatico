from backend.components.components import decodePDF
from backend.components.save_function import save_pdf



class Controller:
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
    





