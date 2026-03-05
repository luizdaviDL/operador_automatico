import { showButtonNext, hiddenSectionFilles,  showTripInput
 } from './visibilitys/visibility.js'

import { ControllerJs } from '../controller/controller.js'


const tripInput = document.getElementById('tripValue') //faturamento
const arrivalInput = document.getElementById('inputArrivalValue') //chegada

const buttomNex = document.getElementById('btnNex')
const inputPfs = document.getElementById('fileInput')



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