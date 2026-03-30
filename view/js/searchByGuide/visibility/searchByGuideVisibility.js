import {hiddenSearchType} from '../../note/note_visibily.js'

const searchByGuideSection = document.getElementById('searchByGuideSection');
const guideAreaPdfForFilter = document.getElementById('guideAreaPdfForFilter');
const textAreaExcel = document.getElementById('textAreaExcel');
const typeFilterInGuide = document.getElementById('typeFilterInGuide');

guideAreaPdfForFilter.style.display = 'none';

export function hiddenTypeFilterInGuide() {
    typeFilterInGuide.style.display = 'none';
}

export function showPdfGuide() {
    guideAreaPdfForFilter.style.display = 'block';
}

export function showSearchByGuide() {
    hiddenSearchType();
    searchByGuideSection.style.display = 'block';
}

export function hiddenSearchByGuide() {
    searchByGuideSection.style.display = 'none';
}


export function showtextAreaExcel() {
    hiddenSearchType();
    textAreaExcel.style.display = 'block';
}

export function hiddentextAreaExcel() {
    textAreaExcel.style.display = 'none';
}

export function showGuideAreaPdfForFilter(){
    guideAreaPdfForFilter.style.display = 'block';
}