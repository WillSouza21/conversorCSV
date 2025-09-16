import tkinter as tk
from tkinter import filedialog, messagebox
import os
import json
import pandas as pd
from algoritmos.bradesco import ler_csv, limpar_csv
from algoritmos.converter_json import converter_para_json

def selecionar_arquivo():
    caminho = filedialog.askopenfilename(
        title="Selecione o arquivo CSV",
        filetypes=[("Arquivos CSV", "*.csv")]
    )
    entrada_arquivo.delete(0, tk.END)
    entrada_arquivo.insert(0, caminho)

def confirmar():
    caminho_csv = entrada_arquivo.get().strip()

    # Verifica se foi selecionado algo
    if not caminho_csv:
        messagebox.showerror("Erro", "Nenhum arquivo selecionado.")
        return

    # Verifica se a extensão é CSV
    if not caminho_csv.lower().endswith(".csv"):
        messagebox.showerror("Erro", "O arquivo selecionado não é um CSV.")
        return

    # Extrair nome do banco a partir do nome do arquivo (ex: bradesco_exemplo.csv -> Bradesco)
    nome_base = os.path.basename(caminho_csv)
    banco = nome_base.split("_")[0].capitalize()

    # Pasta de saída
    pasta_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "arquivos_JSON")
    os.makedirs(pasta_json, exist_ok=True)

    # Nome do arquivo JSON baseado no banco
    nome_json = f"{banco.lower()}_extratos.json"
    caminho_json = os.path.join(pasta_json, nome_json)

    # Verifica se já existe
    if os.path.exists(caminho_json):
        messagebox.showinfo("Aviso", f"O arquivo já foi convertido na pasta:\n{pasta_json}")
        return

    try:
        # Ler e limpar CSV
        df = ler_csv(caminho_csv)
        if df is not None:
            df = limpar_csv(df)

            # Converter para JSON
            dados = converter_para_json(df, banco=banco)

            # Salvar JSON
            with open(caminho_json, "w", encoding="utf-8") as f:
                json.dump(dados, f, ensure_ascii=False, indent=2)

            messagebox.showinfo("Sucesso", f"Arquivo JSON gerado com sucesso em:\n{caminho_json}")
        else:
            messagebox.showerror("Erro", "Não foi possível ler o CSV.")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro ao processar o arquivo:\n{e}")


# Interface
janela = tk.Tk()
janela.title("Conversor CSV para JSON")
janela.geometry("600x400")

# Input do caminho do arquivo
tk.Label(janela, text="Arquivo CSV:").pack(pady=5)
entrada_arquivo = tk.Entry(janela, width=50)
entrada_arquivo.pack(pady=5)

botao_selecionar = tk.Button(janela, text="Selecionar arquivo", command=selecionar_arquivo)
botao_selecionar.pack(pady=5)

# Botões de ação
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=20)

botao_confirmar = tk.Button(frame_botoes, text="Confirmar", command=confirmar, width=15)
botao_confirmar.grid(row=0, column=0, padx=10)


janela.mainloop()
