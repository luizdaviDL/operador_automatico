import {hiddentextAreaExcel,showPdfGuide,hiddenTypeFilterInGuide} from './visibility/searchByGuideVisibility.js'
import { showErro } from '../alerts/alerts.js';
import { ControllerJs } from '../../controller/controller.js';

const processBtnSearchByGuide = document.getElementById('processBtnSearchByGuide');
const typeFilterInGuide = document.getElementById('typeFilterInGuide');
const excelPasteText = document.getElementById('excelPaste');
const filePdfForFilterByGuide = document.getElementById('filePdfForFilterByGuide');

processBtnSearchByGuide.addEventListener('click', () => {
    const value = typeFilterInGuide.value;

    if (!value) {
        showErro()
        return;
    }
    hiddentextAreaExcel();
    hiddenTypeFilterInGuide();
    showPdfGuide();
    filePdfForFilterByGuide.addEventListener('change', () => {
        handle_process();
    });
    

});

function handle_process(){
    const text = excelPasteText.value;
    const files = filePdfForFilterByGuide.files;

    // 🔴 validação obrigatória
    if (!files || files.length === 0) {
        showErro();
        return;
    }
    new ControllerJs().SearchByGuideProcess(files,text)
}
