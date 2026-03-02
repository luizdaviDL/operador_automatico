import { showButtonNext, hiddenSectionFilles, hiddenArrivalInput, hiddenInvoiceInput,
    showArrivalInput, showInvoiceInput, hidenInvoiceInput, hidenArrivalInput,hiddenButtonNext
 } from './visibilitys/visibility.js'

import { ControllerJs } from '../controller/controller.js'


const invoiceInput = document.getElementById('inputinvoice') //faturamento
const arrivalInput = document.getElementById('inputarrival') //chegada

const buttomNex = document.getElementById('btnNex')
const inputPfs = document.getElementById('fileInput')



inputPfs.addEventListener('change', () => {
    hiddenSectionFilles()
    InvoiceInput()
})

export function InvoiceInput() {
    showInvoiceInput();

    invoiceInput.addEventListener('input', () => {
        showButtonNext()
    })
}

export function ArrivalInput() {
    hiddenButtonNext();
    hidenInvoiceInput();
    showArrivalInput();

    arrivalInput.addEventListener('input', ()=>{
        showButtonNext();
    })

    buttomNex.addEventListener('click', () => {
       new ControllerJs().start(inputPfs, invoiceInput, arrivalInput);
    })
}

buttomNex.addEventListener('click', ()=>{
    ArrivalInput();   
})