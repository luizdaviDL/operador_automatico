import { showButtonNextToNote, hiddenSectionFilles,  showTripInput,showguideSection
    ,showLoading,showErro
} from './visibilitys/visibility.js'

import {showNote,hiddenNotesFillesArea,showNoteFilterCamps} from './visibilitys/note_visibily.js'
import { ControllerJs } from '../controller/controller.js'
import {clearValues} from './visibilitys/clearValues.js'


const refreshPage = document.getElementById('refreshPage');
const inputNoteSection = document.getElementById('inputNoteSection') //faturamento
const arrivalInput = document.getElementById('inputArrivalValue') //chegada

const buttomNex = document.getElementById('btnNex')
const btnNexToNote = document.getElementById('btnNexToNote')
//
const inputPfs = document.getElementById('fileInput')
const inputPfsNote = document.getElementById('fileInputNote')
// Get the select element
const selectElement = document.getElementById('searchType');
const filterNoteType = document.getElementById('filterNoteType');

let filterNoteSection = null;

//clear page

refreshPage.addEventListener('click', () => {
    clearValues();
})


selectElement.addEventListener('change', function() {
    const selectedValue = this.value;  
    if (selectedValue === 'guia') {
        showguideSection();

    } else if (selectedValue === 'nota_fiscal') {
        showNote();

        inputPfsNote.addEventListener('change', () => {
            hiddenNotesFillesArea()
            showNoteFilterCamps()
            filterNoteType.addEventListener('change', (event)=>{
                filterNoteSection = event.target.value;
                showButtonNextToNote()
            })
        });
    }
});


btnNexToNote.addEventListener('click', () => {
    const value_input = inputNoteSection.value;

    if (value_input === "" || isNaN(value_input)) {
        showErro();
        return;
    }
    showLoading();
    handle_controller_Note()
});


inputPfs.addEventListener('change', () => {
    hiddenSectionFilles()
    handle_trip()
})

export function handle_trip() {
    showTripInput();

    tripInput.addEventListener('input', () => {
        showButtonNext()
    })
}

export async function handle_to_controller() {

    const response = await new ControllerJs().start(inputPfs, tripInput.value);
    if (response.finded) {
        openBrowser(response.filepath);
    }
}


export async function handle_controller_Note() {

    const response = await new ControllerJs().NoteStartProcess(inputPfsNote, inputNoteSection.value,filterNoteSection);
    if (response.finded) {
        openBrowser(response.filepath);
    }
}

buttomNex.addEventListener('click', ()=>{
    handle_to_controller();   
})

function openBrowser(response) {
    if (!response || !response.pdf) {
        console.error('PDF não encontrado na resposta');
        return;
    }
    
    const caminho = response.pdf.replace(/\\/g, '/');
    window.open('file:///' + caminho, '_blank');
}