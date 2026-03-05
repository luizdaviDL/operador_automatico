import { readPdf } from "../components/componets.js";



export class ControllerJs{

    async start(inputPfs, tripInput) {
        const listPdfsReader = [];

        if (inputPfs && inputPfs.files.length > 0) {
            for (const file of inputPfs.files) {
                const readingPdf = await readPdf(file);
                listPdfsReader.push({
                    data: readingPdf,
                    name: file.name  // ← Adiciona o nome
                });
            }
        }
        const result = await window.pywebview.api.treating_data(listPdfsReader,tripInput);
        return result;
    }
}
