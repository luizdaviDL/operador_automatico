import { showButtonNextToNote
} from './note_visibily.js'
import {showErro,showLoading} from '../alerts/alerts.js'
import {ControllerJs} from '../../controller/controller.js'

const btnNexToNote = document.getElementById('btnNexToNote')
const inputNoteSection = document.getElementById('inputNoteSection') 
const inputPfsNote = document.getElementById('fileInputNote')

export function handle_note_process(filterNoteSection){
    showButtonNextToNote()
    btnNexToNote.addEventListener('click', () => {
        const value_input = inputNoteSection.value;
    
        if (value_input === "" || isNaN(value_input)) {
            showErro();
            return;
        }
        showLoading();
        handle_controller_Note(filterNoteSection)
    });
}

export async function handle_controller_Note(filterNoteSection) {

    const response = await new ControllerJs().NoteStartProcess(inputPfsNote, inputNoteSection.value,filterNoteSection);
    if (response.finded) {
        openBrowser(response.filepath);
    }
}
