import {hiddenSearchType} from '../note/note_visibily.js'


const buttomNex = document.getElementById('btnNexToGuide')
const guideSection = document.getElementById('guide')
const sectionFille = document.getElementById('sectionFille')
const trip_Input = document.getElementById('trip') //faturamento

trip_Input.style.display = 'none'
buttomNex.style.display ='none';

export async function showButtonNext() {
    buttomNex.style.display ='flex';
}
export async function hiddenButtonNext() {
    buttomNex.style.display ='none';
}

export async function showguideSection() {
    guideSection.style.display ='flex';
    hiddenSearchType() 
}


export async function hiddenguideSection() {
    guideSection.style.display ='none';
}

export async function hiddenSectionFilles() {
    sectionFille.style.display ='none';
}

export async function showTripInput() {
    trip_Input.style.display = 'flex'
}

export async function hidenInvoiceInput() {
    trip_Input.style.display = 'none'
}