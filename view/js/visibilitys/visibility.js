const sectionFille = document.getElementById('sectionFille')
const buttomNex = document.getElementById('btnNex')

const invoiceInput = document.getElementById('inputinvoice') //faturamento
const arrivalInput = document.getElementById('inputarrival') //chegada

invoiceInput.style.display = 'none'
arrivalInput.style.display = 'none'


buttomNex.style.display ='none';

export async function showButtonNext() {
    buttomNex.style.display ='flex';
}
export async function hiddenButtonNext() {
    buttomNex.style.display ='none';
}

export async function hiddenSectionFilles() {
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
