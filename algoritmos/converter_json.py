import pandas as pd
from datetime import datetime

def converter_para_json(df, banco="DESCONHECIDO"):
    
    dados_json = []

    # Nomes das colunas do DataFrame que serão usados
    
    data_col =  df.columns[0]
    desc_col =  df.columns[1]
    doc_col =  df.columns[2]
    valor_col =  df.columns[3]

    for _, row in df.iterrows():
        #Fortamantando Data_Hora
        data_str = str(row[data_col]).strip() if pd.notna(row[data_col]) else ""
        hora = "00:00"
        data_hora_formatada = ""

        if data_str:
            # tenta converter formatos como "11/09/25"
            try:
                # converte "25" para "2025"
                data_obj = datetime.strptime(data_str, "%d/%m/%y")
                data_hora_formatada = data_obj.strftime("%Y-%m-%d") + f" {hora}"
            except ValueError:
                # Se não for no formato esperado, mantém vazio
                data_hora_formatada = f"{data_str} {hora}"
        else:
            data_hora_formatada = f"0000-00-00 {hora}"


        descricao = str(row[desc_col]).strip() if pd.notna(row[desc_col]) else ""
        documento = str(row[doc_col]).strip() if pd.notna(row[doc_col]) else ""
        valor_str = str(row[valor_col]).replace('.', '').replace(',', '.').strip() if pd.notna(row[valor_col]) else "0"

        try:
            valor = float(valor_str)
        except ValueError:
            valor = 0.0

        # Filtro para mostrar apenas as transferências
        if descricao.startswith("Transfe Pix") and valor > 0:
            dados_json.append({
            "documento": documento,
            "data_hora": data_hora_formatada,
            "descricao": descricao,
            "valor": valor,
            "origem": banco.upper()
        })

    return dados_json
