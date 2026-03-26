import {hiddenguideSection,hiddenButtonNextToNote} from './visibility.js'
import {hiddenNote,hiddenNotesFillesArea,showSearchType} from './note_visibily.js'


export function clearValues() {
    showSearchType()
    hiddenguideSection()
    hiddenNote()
    hiddenNotesFillesArea()
    hiddenButtonNextToNote()

    // limpa todos os inputs
    const inputs = document.querySelectorAll('input');
    inputs.forEach(input => {
        if (input.type === 'file') {
            input.value = ''; // limpa arquivos
        } else {
                input.value = ''; // limpa texto
        }
    });

    // reseta todos os selects
    const selects = document.querySelectorAll('select');
    selects.forEach(select => {
        select.selectedIndex = 0; // volta pro primeiro option
    });

   
}