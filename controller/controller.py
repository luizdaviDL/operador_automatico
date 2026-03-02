from backend.components.components import decodePDF

class Controller:
    
    def treating_data(self, inputPfs, invoiceInput, arrivalInput):
        
        for i in inputPfs:
            pdfReaded = decodePDF(i['data'])
        
        return 0