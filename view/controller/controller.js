import { readPdf } from "../components/componets.js";



export class ControllerJs{

    async start(inputPfs, invoiceInput, arrivalInput) {
        const listPdfsReader = [];

        if (inputPfs && inputPfs.files.length > 0) {
            for (const file of inputPfs.files) {
                const readingPdf = await readPdf(file);
                listPdfsReader.push(readingPdf);
            }
        }
        await window.pywebview.api.treating_data(listPdfsReader,invoiceInput, arrivalInput);
    }
}
