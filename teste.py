import importlib
import re
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading

# Tentativa de import dinâmico do pytesseract para evitar erro de análise estática
try:
    pytesseract = importlib.import_module('pytesseract')
except Exception:
    pytesseract = None

class LeitorNotaDevolucao:
    def __init__(self, caminho_tesseract=None, callback_log=None):
        """
        Inicializa o leitor de notas de devolução
        
        Args:
            caminho_tesseract: Caminho para o executável do Tesseract
            callback_log: Função para mostrar logs na interface
        """
        self._tesseract_cmd = caminho_tesseract
        self.callback_log = callback_log
        
        if caminho_tesseract and pytesseract:
            try:
                pytesseract.pytesseract.tesseract_cmd = caminho_tesseract
            except Exception:
                pass
    
    def log(self, mensagem):
        """Função para fazer log"""
        print(mensagem)
        if self.callback_log:
            self.callback_log(mensagem)
    
    def extrair_texto_pdf(self, caminho_pdf, dpi=300):
        """
        Converte PDF para imagem e extrai texto usando OCR
        """
        try:
            # Importa pdf2image em tempo de execução
            try:
                pdf2image = importlib.import_module('pdf2image')
                convert_from_path = pdf2image.convert_from_path
            except Exception:
                raise RuntimeError(
                    "pdf2image não está instalado. Instale com: pip install pdf2image"
                )

            self.log("📄 Convertendo PDF para imagens...")
            imagens = convert_from_path(caminho_pdf, dpi=dpi)
            self.log(f"✅ {len(imagens)} página(s) convertida(s)")
            
            # Importa pytesseract
            try:
                pytesseract_local = pytesseract or importlib.import_module('pytesseract')
            except Exception:
                raise RuntimeError(
                    "pytesseract não está instalado. Instale com: pip install pytesseract"
                )

            # Configura o executável do Tesseract
            if self._tesseract_cmd:
                try:
                    pytesseract_local.pytesseract.tesseract_cmd = self._tesseract_cmd
                except Exception:
                    pass
            
            texto_completo = ""
            
            # Processa cada página
            for i, imagem in enumerate(imagens):
                self.log(f"📝 Processando página {i+1} com OCR...")
                texto_pagina = pytesseract_local.image_to_string(imagem, lang='por')
                texto_completo += texto_pagina + "\n"
                self.log(f"  ✓ Página {i+1} processada")
            
            return texto_completo
            
        except Exception as e:
            self.log(f"❌ Erro: {e}")
            return None
    
    def extrair_valores_nota(self, texto):
        """
        Extrai valores específicos da nota de devolução usando regex
        """
        valores = {}
        
        if not texto:
            return valores
        
        # Padrões de regex para encontrar valores comuns
        padroes = {
            'numero_nota': r'(?:nota|n[°º]?\s*:?\s*)(\d+)',
            'cnpj': r'(\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})',
            'valor_total': r'(?:valor\s*total|total\s*da\s*nota)[^\d]*([\d.,]+)',
            'data_emissao': r'(\d{2}/\d{2}/\d{4})',
        }
        
        # Aplica os padrões
        for chave, padrao in padroes.items():
            resultados = re.findall(padrao, texto, re.IGNORECASE)
            if resultados:
                valores[chave] = resultados[0] if len(resultados) == 1 else resultados
        
        # Tenta encontrar itens da tabela (formato específico)
        linhas_produtos = re.findall(
            r'(\d{6})\s+([A-Za-zçÇãÃáÁéÉíÍóÓúÚ\s]+?)\s+(\d{8})\s+(\d{3})\s+(\d{4})\s+(\w+)\s+(\d+)\s+([\d.,]+)\s+([\d.,]+)',
            texto
        )
        
        if linhas_produtos:
            valores['tabela_produtos'] = []
            for linha in linhas_produtos:
                produto = {
                    'codigo': linha[0],
                    'descricao': linha[1].strip(),
                    'ncm': linha[2],
                    'cst': linha[3],
                    'cfop': linha[4],
                    'unidade': linha[5],
                    'quantidade': linha[6],
                    'valor_unitario': linha[7],
                    'valor_total': linha[8]
                }
                valores['tabela_produtos'].append(produto)
        
        return valores
    
    def processar_nota(self, caminho_pdf):
        """
        Processa uma nota de devolução completa
        """
        self.log(f"\n📄 Processando: {os.path.basename(caminho_pdf)}")
        self.log("-" * 50)
        
        # Extrai texto do PDF
        texto = self.extrair_texto_pdf(caminho_pdf)
        
        if texto:
            self.log(f"✅ Texto extraído ({len(texto)} caracteres)")
            
            # Extrai valores
            valores = self.extrair_valores_nota(texto)
            
            # Exibe resultados
            self.log("\n📊 VALORES ENCONTRADOS:")
            if not valores:
                self.log("  Nenhum valor encontrado")
            else:
                for chave, valor in valores.items():
                    if chave != 'tabela_produtos':
                        self.log(f"  {chave}: {valor}")
                
                if 'tabela_produtos' in valores:
                    self.log(f"\n📦 PRODUTOS: {len(valores['tabela_produtos'])}")
            
            return valores
        else:
            self.log("❌ Falha ao extrair texto")
            return None

class AppNotasFiscais:
    def __init__(self, root):
        self.root = root
        self.root.title("Leitor de Notas Fiscais de Devolução")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Configura o Tesseract
        self.CAMINHO_TESSERACT = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        
        # Inicializa o leitor
        self.leitor = LeitorNotaDevolucao(self.CAMINHO_TESSERACT, self.atualizar_log)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura a interface do usuário"""
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        titulo = ttk.Label(main_frame, text="📄 LEITOR DE NOTAS FISCAIS DE DEVOLUÇÃO", 
                          font=('Arial', 16, 'bold'))
        titulo.grid(row=0, column=0, columnspan=3, pady=10)
        
        # Frame para seleção de arquivo
        frame_arquivo = ttk.LabelFrame(main_frame, text="Selecionar Arquivo", padding="10")
        frame_arquivo.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Label do arquivo
        self.label_arquivo = ttk.Label(frame_arquivo, text="Nenhum arquivo selecionado", 
                                       foreground='gray')
        self.label_arquivo.grid(row=0, column=0, padx=5)
        
        # Botões
        btn_selecionar = ttk.Button(frame_arquivo, text="📂 Selecionar PDF", 
                                   command=self.selecionar_arquivo)
        btn_selecionar.grid(row=0, column=1, padx=5)
        
        self.btn_processar = ttk.Button(frame_arquivo, text="🔍 Processar Nota", 
                                       command=self.processar_nota, state='disabled')
        self.btn_processar.grid(row=0, column=2, padx=5)
        
        # Frame para configurações
        frame_config = ttk.LabelFrame(main_frame, text="Configurações", padding="10")
        frame_config.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Caminho do Tesseract
        ttk.Label(frame_config, text="Tesseract OCR:").grid(row=0, column=0, sticky=tk.W)
        self.entry_tesseract = ttk.Entry(frame_config, width=60)
        self.entry_tesseract.insert(0, self.CAMINHO_TESSERACT)
        self.entry_tesseract.grid(row=0, column=1, padx=5)
        
        ttk.Button(frame_config, text="🔧 Testar", 
                  command=self.testar_tesseract).grid(row=0, column=2)
        
        # Frame para resultados
        frame_resultados = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        frame_resultados.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Treeview para mostrar resultados
        self.tree = ttk.Treeview(frame_resultados, columns=('valor',), height=5)
        self.tree.heading('#0', text='Campo')
        self.tree.heading('valor', text='Valor Encontrado')
        self.tree.column('#0', width=200)
        self.tree.column('valor', width=400)
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Scrollbar para a treeview
        scrollbar = ttk.Scrollbar(frame_resultados, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Frame para log
        frame_log = ttk.LabelFrame(main_frame, text="Log de Processamento", padding="10")
        frame_log.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Text widget para log
        self.text_log = tk.Text(frame_log, height=10, width=80, wrap=tk.WORD)
        self.text_log.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar para o log
        scroll_log = ttk.Scrollbar(frame_log, orient=tk.VERTICAL, command=self.text_log.yview)
        scroll_log.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.text_log.configure(yscrollcommand=scroll_log.set)
        
        # Frame para botões de ação
        frame_acoes = ttk.Frame(main_frame)
        frame_acoes.grid(row=5, column=0, columnspan=3, pady=10)
        
        ttk.Button(frame_acoes, text="💾 Salvar Resultados", 
                  command=self.salvar_resultados).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_acoes, text="🔄 Limpar", 
                  command=self.limpar_tudo).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_acoes, text="❌ Fechar", 
                  command=self.root.quit).pack(side=tk.LEFT, padx=5)
        
        # Configurar grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        frame_resultados.columnconfigure(0, weight=1)
        frame_resultados.rowconfigure(0, weight=1)
        frame_log.columnconfigure(0, weight=1)
        frame_log.rowconfigure(0, weight=1)
        
        # Variáveis
        self.arquivo_selecionado = None
        self.ultimos_resultados = None
    
    def selecionar_arquivo(self):
        """Abre diálogo para selecionar arquivo PDF"""
        arquivo = filedialog.askopenfilename(
            title="Selecione uma nota fiscal",
            filetypes=[("Arquivos PDF", "*.pdf"), ("Todos os arquivos", "*.*")]
        )
        
        if arquivo:
            self.arquivo_selecionado = arquivo
            self.label_arquivo.config(text=f"📁 {os.path.basename(arquivo)}", 
                                     foreground='black')
            self.btn_processar.config(state='normal')
            self.atualizar_log(f"✅ Arquivo selecionado: {arquivo}")
    
    def processar_nota(self):
        """Processa a nota selecionada em thread separada"""
        if not self.arquivo_selecionado:
            return
        
        # Atualiza o caminho do Tesseract
        self.CAMINHO_TESSERACT = self.entry_tesseract.get()
        self.leitor._tesseract_cmd = self.CAMINHO_TESSERACT
        
        # Desabilita botões durante processamento
        self.btn_processar.config(state='disabled')
        self.atualizar_log("\n🚀 Iniciando processamento...")
        
        # Processa em thread separada para não travar a interface
        thread = threading.Thread(target=self._processar_thread)
        thread.start()
    
    def _processar_thread(self):
        """Processa a nota em thread separada"""
        try:
            self.ultimos_resultados = self.leitor.processar_nota(self.arquivo_selecionado)
            
            if self.ultimos_resultados:
                # Atualiza a interface com os resultados
                self.root.after(0, self.mostrar_resultados)
            else:
                self.root.after(0, lambda: self.atualizar_log("❌ Nenhum resultado encontrado"))
        
        except Exception as e:
            self.root.after(0, lambda: self.atualizar_log(f"❌ Erro: {e}"))
        
        finally:
            self.root.after(0, lambda: self.btn_processar.config(state='normal'))
    
    def mostrar_resultados(self):
        """Mostra os resultados na treeview"""
        # Limpa treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not self.ultimos_resultados:
            return
        
        # Adiciona resultados principais
        for chave, valor in self.ultimos_resultados.items():
            if chave != 'tabela_produtos':
                if isinstance(valor, list):
                    valor = ', '.join(str(v) for v in valor)
                self.tree.insert('', 'end', text=chave, values=(valor,))
        
        # Adiciona produtos
        if 'tabela_produtos' in self.ultimos_resultados:
            produtos = self.ultimos_resultados['tabela_produtos']
            self.tree.insert('', 'end', text=f"📦 Total de produtos", 
                           values=(len(produtos),))
            
            for i, produto in enumerate(produtos[:5], 1):
                self.tree.insert('', 'end', 
                               text=f"  Produto {i}", 
                               values=(f"{produto['codigo']} - {produto['descricao'][:50]}",))
    
    def testar_tesseract(self):
        """Testa se o Tesseract está funcionando"""
        caminho = self.entry_tesseract.get()
        if os.path.exists(caminho):
            self.atualizar_log(f"✅ Tesseract encontrado em: {caminho}")
        else:
            self.atualizar_log(f"❌ Tesseract NÃO encontrado em: {caminho}")
    
    def atualizar_log(self, mensagem):
        """Atualiza o widget de log"""
        self.text_log.insert(tk.END, mensagem + "\n")
        self.text_log.see(tk.END)
    
    def salvar_resultados(self):
        """Salva os resultados em CSV"""
        if not self.ultimos_resultados:
            messagebox.showwarning("Aviso", "Nenhum resultado para salvar!")
            return
        
        from datetime import datetime
        
        nome_csv = f"resultado_nota_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        try:
            import csv
            with open(nome_csv, 'w', newline='', encoding='utf-8') as arquivo_csv:
                escritor = csv.writer(arquivo_csv)
                escritor.writerow(['Campo', 'Valor'])
                
                for chave, valor in self.ultimos_resultados.items():
                    if chave != 'tabela_produtos':
                        if isinstance(valor, list):
                            valor = ', '.join(str(v) for v in valor)
                        escritor.writerow([chave, valor])
                
                if 'tabela_produtos' in self.ultimos_resultados:
                    escritor.writerow([])
                    escritor.writerow(['PRODUTOS'])
                    for produto in self.ultimos_resultados['tabela_produtos']:
                        escritor.writerow([produto['codigo'], produto['descricao']])
            
            self.atualizar_log(f"✅ Resultados salvos em: {nome_csv}")
            messagebox.showinfo("Sucesso", f"Resultados salvos em: {nome_csv}")
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar: {e}")
    
    def limpar_tudo(self):
        """Limpa todos os campos"""
        self.arquivo_selecionado = None
        self.label_arquivo.config(text="Nenhum arquivo selecionado", foreground='gray')
        self.btn_processar.config(state='disabled')
        
        # Limpa treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Limpa log
        self.text_log.delete(1.0, tk.END)
        
        self.ultimos_resultados = None

def main():
    root = tk.Tk()
    app = AppNotasFiscais(root)
    root.mainloop()

if __name__ == "__main__":
    main()