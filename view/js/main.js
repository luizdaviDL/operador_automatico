import { showButtonNext, hiddenSectionFilles, hiddenArrivalInput, hiddenInvoiceInput,
    showArrivalInput, showInvoiceInput, hidenInvoiceInput, hidenArrivalInput,hiddenButtonNext
 } from './visibilitys/visibility.js'

import { ControllerJs } from '../controller/controller.js'


const invoiceInput = document.getElementById('inputInvoiceValue') //faturamento
const arrivalInput = document.getElementById('inputArrivalValue') //chegada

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
       new ControllerJs().start(inputPfs, invoiceInput.value, arrivalInput.value);
    })
}

buttomNex.addEventListener('click', ()=>{
    ArrivalInput();   
})