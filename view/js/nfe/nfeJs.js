import { showButtonNext,
    showArrivalInput, showInvoiceInput, hidenInvoiceInput, hidenArrivalInput,hiddenButtonNext
 } from './visibilitys/nfeVisibility.js'

import { ControllerJs } from '../../controller/controller.js'

const inputPfs = document.getElementById('nfeInputsPdfs')
const invoiceInput = document.getElementById('inputInvoiceValue') //faturamento
const arrivalInput = document.getElementById('inputArrivalValue') //chegada

const buttomNex = document.getElementById('btnNex')

export function handle_nfe_process() {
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
       new ControllerJs().NfeStartProcess(inputPfs, invoiceInput.value, arrivalInput.value);
    })
}

buttomNex.addEventListener('click', ()=>{
    ArrivalInput();   
})