import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess
import os
import threading

# 3. Configuração do FFmpeg (Fácil de modificar)
# O script irá substituir {input} e {output} automaticamente.
# Adicionei o "-y" para sobrescrever silenciosamente se você rodar o mesmo arquivo duas vezes.
FFMPEG_CMD = [
    "ffmpeg", "-y", "-i", "{input}",
    "-c:v", "mpeg4", "-vtag", "xvid", "-vf", "scale=640:480", "-b:v", "1200k",
    "-c:a", "libmp3lame", "-b:a", "128k", "-ac", "2",
    "{output}"
]

class ConversorSMSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor de Vídeo - PS2 SMS")
        self.root.geometry("450x300")
        self.root.resizable(False, False)

        self.arquivos_entrada = []
        self.pasta_destino = ""

        # --- Interface (Objetivo 2) ---
        tk.Label(root, text="1. Escolha os episódios ou filmes:", font=("Arial", 10, "bold")).pack(pady=(15, 5))
        tk.Button(root, text="Selecionar Arquivos", command=self.selecionar_arquivos).pack()
        
        self.lbl_arquivos = tk.Label(root, text="Nenhum arquivo selecionado.", fg="gray")
        self.lbl_arquivos.pack(pady=(0, 15))

        tk.Label(root, text="2. Escolha onde salvar (Opcional):", font=("Arial", 10, "bold")).pack(pady=(5, 5))
        tk.Button(root, text="Selecionar Destino", command=self.selecionar_destino).pack()
        
        self.lbl_destino = tk.Label(root, text="Destino: Mesma pasta dos originais", fg="gray")
        self.lbl_destino.pack(pady=(0, 15))

        self.btn_converter = tk.Button(root, text="CONVERTER", command=self.iniciar_conversao, 
                                       bg="#2d89ef", fg="white", font=("Arial", 11, "bold"), width=20)
        self.btn_converter.pack(pady=10)

        self.lbl_status = tk.Label(root, text="", font=("Arial", 9, "italic"))
        self.lbl_status.pack()

    def selecionar_arquivos(self):
        arquivos = filedialog.askopenfilenames(title="Selecione os vídeos")
        if arquivos:
            self.arquivos_entrada = arquivos
            self.lbl_arquivos.config(text=f"{len(arquivos)} arquivo(s) selecionado(s).", fg="black")

    def selecionar_destino(self):
        pasta = filedialog.askdirectory(title="Selecione a pasta de destino")
        if pasta:
            self.pasta_destino = pasta
            self.lbl_destino.config(text=f"Destino: {pasta}", fg="black")

    def iniciar_conversao(self):
        if not self.arquivos_entrada:
            messagebox.showwarning("Atenção", "Por favor, selecione ao menos um arquivo para converter.")
            return

        # Desabilita o botão para evitar múltiplos cliques
        self.btn_converter.config(state=tk.DISABLED)
        
        # Roda o processamento em uma thread separada para não congelar a interface
        threading.Thread(target=self.processar_arquivos, daemon=True).start()

    def processar_arquivos(self):
        total = len(self.arquivos_entrada)
        
        for index, caminho_entrada in enumerate(self.arquivos_entrada, start=1):
            nome_arquivo = os.path.basename(caminho_entrada)
            nome_sem_ext, _ = os.path.splitext(nome_arquivo)
            
            # 4. Manter o nome e mudar apenas para .avi
            nome_saida = f"{nome_sem_ext}.avi"
            
            # Define o caminho final dependendo se o usuário escolheu uma pasta
            if self.pasta_destino:
                caminho_saida = os.path.join(self.pasta_destino, nome_saida)
            else:
                pasta_original = os.path.dirname(caminho_entrada)
                caminho_saida = os.path.join(pasta_original, nome_saida)

            self.lbl_status.config(text=f"Convertendo ({index}/{total}): {nome_arquivo}...")
            
            # 1 e 3. Montando o comando exato do FFmpeg
            comando_final = [
                arg.format(input=caminho_entrada, output=caminho_saida) if '{' in arg else arg 
                for arg in FFMPEG_CMD
            ]

            try:
                # Executa o FFmpeg em background
                subprocess.run(comando_final, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except subprocess.CalledProcessError:
                messagebox.showerror("Erro", f"Falha ao converter o arquivo:\n{nome_arquivo}")
                self.lbl_status.config(text="Erro na conversão.")
                self.btn_converter.config(state=tk.NORMAL)
                return

        self.lbl_status.config(text="Processo Finalizado com Sucesso!")
        messagebox.showinfo("Concluído", f"Todos os {total} vídeos foram convertidos e estão prontos para o PS2.")
        self.btn_converter.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk()
    app = ConversorSMSApp(root)
    root.mainloop()