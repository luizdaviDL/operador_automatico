const loading = document.getElementById('loading') 
const erro = document.getElementById('erro') 
const successProcess = document.getElementById('successProcess')
const erroProcess = document.getElementById('erroProcess')


export function showLoading() {
    loading.style.display = 'flex';
}

export function hiddenLoading() {
    loading.style.display = 'none';
}

// ERRO
export function showErro() {
    hiddenLoading()
    erro.style.display = 'flex';
    setTimeout(() => {
        erro.style.display = 'none';
    }, 5000); // 5000ms = 5 segundos
}

export async function showSuccessAlert() {
    hiddenLoading()
    successProcess.style.display ='flex';
    setTimeout(() => {
        successProcess.style.display = 'none';
    }, 5000); // 5000ms = 5 segundos
}