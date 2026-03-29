import {hiddenSearchType} from '../../note/note_visibily.js'

const sectionFille = document.getElementById('sectionFilleNfe')
const buttomNex = document.getElementById('btnNex')

const invoiceInput = document.getElementById('inputinvoice') //faturamento
const arrivalInput = document.getElementById('inputarrival') //chegada
const nfe_section = document.getElementById('nfe_section') //chegada

invoiceInput.style.display = 'none'
arrivalInput.style.display = 'none'
nfe_section.style.display = 'none'


buttomNex.style.display ='none';

export async function showNfe_section() {
    hiddenSearchType()
    nfe_section.style.display ='flex';
}
export async function hiddeNfe_section() {
    nfe_section.style.display ='none';
}


export async function showButtonNext() {
    buttomNex.style.display ='flex';
}
export async function hiddenButtonNext() {
    buttomNex.style.display ='none';
}

export async function hiddenSectionFillesNfe() {
    sectionFille.style.display ='none';
}

export async function hiddenInvoiceInput() {
    invoiceInput.style.display ='none';
}

export async function hiddenArrivalInput() {
    arrivalInput.style.display ='none';
}

export async function showInvoiceInput() {
    invoiceInput.style.display = 'flex'
}

export async function hidenInvoiceInput() {
    invoiceInput.style.display = 'none'
}

export async function showArrivalInput() {
    arrivalInput.style.display = 'flex'
}

export async function hidenArrivalInput() {
    arrivalInput.style.display = 'none'
}
