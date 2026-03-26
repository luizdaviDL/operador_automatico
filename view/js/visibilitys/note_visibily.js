import {hiddenguideSection} from './visibility.js'

const searchType = document.getElementById('searchType');
const note = document.getElementById("noteSection");
const notesFillesArea = document.getElementById("selectNoteFilles")
const noteFilterCamps = document.getElementById("filter_note_camp")


// NOTE
export async function showNote() {
    note.style.display = 'flex';
    hiddenSearchType() 
    hiddenguideSection()
}


export async function hiddenSearchType() {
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