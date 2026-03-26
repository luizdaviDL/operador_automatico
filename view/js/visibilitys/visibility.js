import {hiddenNote} from './note_visibily.js'



const sectionFille = document.getElementById('sectionFille')
const buttomNex = document.getElementById('btnNexToNote')
const guideSection = document.getElementById('guide')
const successProcess = document.getElementById('successProcess')
const erroProcess = document.getElementById('erroProcess')

const trip_Input = document.getElementById('trip') //faturamento
const loading = document.getElementById('loading') 
const erro = document.getElementById('erro') 


trip_Input.style.display = 'none'
buttomNex.style.display ='none';

//Alerts 
// LOADING
export function showLoading() {
    loading.style.display = 'flex';
}

export function hiddenLoading() {
    loading.style.display = 'none';
}

// ERRO
export function showErro() {
    hiddenLoading()
    erro.style.display = 'flex';
    setTimeout(() => {
        erro.style.display = 'none';
    }, 5000); // 5000ms = 5 segundos
}

export async function showSuccessAlert() {
    hiddenLoading()
    successProcess.style.display ='flex';
    setTimeout(() => {
        successProcess.style.display = 'none';
    }, 5000); // 5000ms = 5 segundos
}

export async function showguideSection() {
    guideSection.style.display ='flex';
    hiddenNote()
}


export async function hiddenguideSection() {
    guideSection.style.display ='none';
}

export async function showButtonNextToNote() {
    buttomNex.style.display ='flex';
}
export async function hiddenButtonNextToNote() {
    buttomNex.style.display ='none';
}

export async function hiddenSectionFilles() {
    sectionFille.style.display ='none';
}

export async function hiddenInvoiceInput() {
    trip_Input.style.display ='none';
}


export async function showTripInput() {
    trip_Input.style.display = 'flex'
}

export async function hidenInvoiceInput() {
    trip_Input.style.display = 'none'
}


