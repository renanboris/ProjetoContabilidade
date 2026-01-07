#A Lógica Pesada: Cálculos, Regras de Negócio
import pandas as pd
import os

def processar_faturamento(caminho_arquivo: str):
    """
    Lê o CSV, filtra créditos e calcula o imposto.
    Retorna uma tupla: (faturamento_total, valor_imposto)
    """
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")

    try:
        # Leitura dos dados
        df = pd.read_csv(caminho_arquivo, low_memory=False)
        
        # Tratamento básico (garantir que valores são numéricos)
        # O replace é para casos onde o CSV vem com vírgula decimal brasileira "1.000,00"
        if df['valor'].dtype == 'O': 
            df['valor'] = df['valor'].astype(str).str.replace(',', '.').astype(float)

        # Regra de Negócio: Somar apenas 'credito'
        df_credito = df[df['tipo'] == 'credito']
        faturamento_total = df_credito['valor'].sum()

        # Regra de Negócio: Aplicar 6% (Simples Nacional - Anexo III hipotético)
        imposto = faturamento_total * 0.06

        return faturamento_total, imposto

    except Exception as e:
        print(f"Erro no processamento do arquivo: {e}")
        raise