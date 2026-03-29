import {hiddenSectionFilles,  showTripInput, showButtonNext
} from '../guide/guideVisibility.js'
import { ControllerJs } from '../../controller/controller.js'
import {showLoading,showErro} from '../alerts/alerts.js'

const btnNexToGuide = document.getElementById('btnNexToGuide')
const inputPfs = document.getElementById('filePdfsGuide')
const tripInput = document.getElementById('tripValue')

export function handle_guide_process() {
    tripInput.addEventListener('input', () => {
        showButtonNext()
    })
    btnNexToGuide.addEventListener('click', () => {
    const value_input = tripInput.value;

        if (value_input === "" || isNaN(value_input)) {
            showErro();
            return;
        }
        showLoading();
        handle_to_controller()
    });

}


inputPfs.addEventListener('change', () => {
    hiddenSectionFilles()
    handle_trip()
})

export function handle_trip() {
    showTripInput();

    tripInput.addEventListener('input', () => {
        showButtonNext()
    })
}

export async function handle_to_controller() {

    const response = await new ControllerJs().start(inputPfs, tripInput.value);
    if (response.finded) {
        openBrowser(response.filepath);
    }
}