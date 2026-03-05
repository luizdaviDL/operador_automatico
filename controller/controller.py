from backend.components.components import decodePDF


class Controller:
    def treating_data(self, inputPdfs, tripInput):
        for pdf in inputPdfs:
            decoded_data = decodePDF(pdf['data'], tripInput, pdf['name'])
            if decoded_data.get("finded"):
                return decoded_data
        return {"finded": False}

        # ✅ Correct method name
       # groupValues = group_by_client(decoded_records)
       # addingColumns = adding_columns(groupValues, invoiceInput, arrivalInput)
       # save_dataframe_to_excel(addingColumns)


