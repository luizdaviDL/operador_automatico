const sectionFille = document.getElementById('sectionFille')
const buttomNex = document.getElementById('btnNex')

const trip_Input = document.getElementById('trip') //faturamento


trip_Input.style.display = 'none'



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
    trip_Input.style.display ='none';
}


export async function showTripInput() {
    trip_Input.style.display = 'flex'
}

export async function hidenInvoiceInput() {
    trip_Input.style.display = 'none'
}


