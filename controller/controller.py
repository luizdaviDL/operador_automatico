from backend.components.components import decodePDF
from backend.components.save_function import save_dataframe_to_excel
from backend.components.components import group_by_client, adding_columns

class Controller:

    def treating_data(self, inputPdfs, invoiceInput, arrivalInput):
        """
        Process a list of PDF base64 inputs, decode them,
        and return a grouped DataFrame by client name.
        """

        decoded_records = []

        # O(n)
        for pdf in inputPdfs:
            decoded_data = decodePDF(pdf['data'])

            if "error" not in decoded_data:
                decoded_records.append(decoded_data)

        # ✅ Correct method name
        groupValues = group_by_client(decoded_records)
        addingColumns = adding_columns(groupValues, invoiceInput, arrivalInput)
        save_dataframe_to_excel(addingColumns)


