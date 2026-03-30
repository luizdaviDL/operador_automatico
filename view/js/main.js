
import {handle_note_process} from './note/noteJs.js'
import {showNfe_section} from './nfe/visibilitys/nfeVisibility.js'
import {showguideSection,hiddenSectionFilles,showTripInput} from './guide/guideVisibility.js'

import {showNote,hiddenNotesFillesArea,showNoteFilterCamps, showSearchType} from './note/note_visibily.js'
import { ControllerJs } from '../controller/controller.js'
import {clearValues} from './visibilitys/clearValues.js'
import {handle_guide_process} from './guide/guideJs.js'
import { hiddenSectionFillesNfe} from './nfe/visibilitys/nfeVisibility.js'
import {handle_nfe_process} from './nfe/nfeJs.js'
import {showSearchByGuide} from './searchByGuide/visibility/searchByGuideVisibility.js'

const refreshPage = document.getElementById('refreshPage');

const tripValue = document.getElementById('tripValue') //chegada


const nfeInputsPdfs = document.getElementById('nfeInputsPdfs')
const inputPfsNote = document.getElementById('fileInputNote')
const filePdfsGuide = document.getElementById('filePdfsGuide')
// Get the select element
const selectElement = document.getElementById('searchType');
const searchTypeShear = document.getElementById('searchTypeShear');
const filterNoteType = document.getElementById('filterNoteType');

let filterNoteSection = null;

//clear page

refreshPage.addEventListener('click', () => {
    clearValues();
})


selectElement.addEventListener('change', function() {
    const selectedValue = this.value;  
    if (selectedValue === 'guia') {
        showguideSection();
        filePdfsGuide.addEventListener('change', () => {
            hiddenSectionFilles()
            showTripInput()
            handle_guide_process()
        });

    } else if (selectedValue === 'nota_fiscal') {
        showNote();

        inputPfsNote.addEventListener('change', () => {
            hiddenNotesFillesArea()
            showNoteFilterCamps()
            filterNoteType.addEventListener('change', (event)=>{
                filterNoteSection = event.target.value;
                handle_note_process(filterNoteSection)
            })
        });
    }else if (selectedValue === 'nf_e') {
        showNfe_section();

        nfeInputsPdfs.addEventListener('change', () => {
            hiddenSectionFillesNfe()
            handle_nfe_process()
            
        });
    }
});


searchTypeShear.addEventListener('change', function() {
    const selectedValue = this.value;
    if (selectedValue === 'produtByGuide') {
        showSearchByGuide();

    }
})





