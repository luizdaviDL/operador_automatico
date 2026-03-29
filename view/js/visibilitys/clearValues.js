// visibilitys/clearValues.js

import {
    hiddenguideSection,
    hiddenButtonNext,
    hidenInvoiceInput
} from '../guide/guideVisibility.js'

import {
    hiddenNote,
    hiddenButtonNextToNote,
    showSearchType,
    hiddenNoteFilterCamps,
    hiddenNotesFillesArea
} from '../note/note_visibily.js'

export function clearValues() {

    // 🔹 INPUTS
    document.getElementById('tripValue').value = '';
    document.getElementById('inputNoteSection').value = '';

    // 🔹 FILE INPUTS (FORMA CORRETA)
    document.getElementById('filePdfsGuide').value = '';
    document.getElementById('fileInputNote').value = '';

    // 🔹 SELECTS
    document.getElementById('searchType').selectedIndex = 0;
    document.getElementById('filterNoteType').selectedIndex = 0;

    // 🔹 ALERTAS
    document.getElementById('loading').style.display = 'none';
    document.getElementById('erro').style.display = 'none';
    document.getElementById('erroProcess').style.display = 'none';
    document.getElementById('successProcess').style.display = 'none';

    // 🔹 GUIA
    hiddenguideSection();
    hiddenButtonNext();
    hidenInvoiceInput();

    // 🔹 NOTA
    hiddenNote();
    hiddenButtonNextToNote();
    hiddenNoteFilterCamps();
    hiddenNotesFillesArea();

    // 🔹 VOLTA MENU INICIAL
    showSearchType();

    // 🔥 IMPORTANTE: limpar listeners clonando elementos

    resetElement('filePdfsGuide');
    resetElement('fileInputNote');
    resetElement('btnNexToGuide');
    resetElement('btnNexToNote');
}

// 🚀 REMOVE TODOS EVENT LISTENERS
function resetElement(id) {
    const oldElement = document.getElementById(id);
    if (!oldElement) return;

    const newElement = oldElement.cloneNode(true);
    oldElement.parentNode.replaceChild(newElement, oldElement);
}