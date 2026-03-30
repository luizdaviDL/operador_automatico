import { readPdf } from "../components/componets.js";
import { showSuccessAlert, showErro } from "../js/alerts/alerts.js";


export class ControllerJs{

    async SearchByGuideProcess(pdf, filePdfForFilterByGuide) {
        const readingPdf = await readPdf(pdf[0]);
        const result = await window.pywebview.api.shearch_by_guide(readingPdf, filePdfForFilterByGuide);
    }

    async NfeStartProcess(inputPfs, invoiceInput, arrivalInput) {
        const listPdfsReader = [];

        if (inputPfs && inputPfs.files.length > 0) {
            for (const file of inputPfs.files) {
                const readingPdf = await readPdf(file);
                listPdfsReader.push(readingPdf);
            }
        }
        const result = await window.pywebview.api.treating_nfe_piso(listPdfsReader,invoiceInput, arrivalInput);
        if(result['finded']==false){
            showErro();
        }
        showSuccessAlert();    
    }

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
        if(result['finded']==false){
            showErro();
        }
        showSuccessAlert();    
    }

    async NoteStartProcess(inputPfs, tripInput, typeSelected) {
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

        if(typeSelected === "note"){
            const result = await window.pywebview.api.shearch_by_note(listPdfsReader,tripInput);
            if(result['finded']==false){
                showErro();
            }
            showSuccessAlert();            
        }

        const result = await window.pywebview.api.shearch_by_tripNumer(listPdfsReader,tripInput);
        if(result['finded']==false){
            showErro();
        }
        showSuccessAlert();            

    }
}
