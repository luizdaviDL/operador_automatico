export async function readPdf(file) {
    return new Promise((resolve, reject) => {
        try {
            if (file) {
                const reader = new FileReader();
                reader.onload = function(event) {
                    const base64String = event.target.result.split(',')[1];       
                    resolve({ status: true, data: base64String }); // Retorna um objeto
                };
                reader.onerror = function(erro) {
                    reject({ status: false, error: erro });
                };
                reader.readAsDataURL(file); // Lê o arquivo como URL de dados
            } else {
                reject({ status: false, error: "Erro: selecione um arquivo" });
            }
        } catch (e) {
            reject({ status: false, error: e });
        }
    });
}