import {hiddenguideSection} from '../guide/guideVisibility.js'

const searchType = document.getElementById('searchTypeSection');
const note = document.getElementById("noteSection");
const notesFillesArea = document.getElementById("selectNoteFilles")
const noteFilterCamps = document.getElementById("filter_note_camp")
const btnNexToNote = document.getElementById('btnNexToNote')

// NOTE
export async function showNote() {
    note.style.display = 'flex';
    hiddenSearchType() 
    hiddenguideSection()
}

export async function showButtonNextToNote() {
    btnNexToNote.style.display = 'flex';
}

export async function hiddenButtonNextToNote() {
    btnNexToNote.style.display = 'none';
}


export async function hiddenSearchType() {
    searchType.classList.remove('d-flex');
    searchType.style.display = 'none';
}

export async function showSearchType() {
    searchType.style.display = 'flex';
}

export async function hiddenNote() {
    note.style.display = 'none';
}

// NOTES FILLES AREA
export async function showNotesFillesArea() {
    notesFillesArea.style.display = 'flex';
}

export async function hiddenNotesFillesArea() {
    notesFillesArea.style.display = 'none';
}

// NOTE FILTER CAMPS
export async function showNoteFilterCamps() {
    noteFilterCamps.style.display = 'flex';
}

export async function hiddenNoteFilterCamps() {
    noteFilterCamps.style.display = 'none';
}