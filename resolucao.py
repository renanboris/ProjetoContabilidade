import pandas as pd
import numpy as np
import os

local_arquivo = os.path.join('input', 'transacoes.csv')

df_transacoes = pd.read_csv(local_arquivo, low_memory=False)

df_transacoes_credito = df_transacoes[df_transacoes['tipo'] == 'credito']

faturamento = df_transacoes_credito['valor'].values
soma_faturamento = np.sum(faturamento)

#Cálculo de Imposto Simples Nacional (6%)
imposto_simples_nacional = soma_faturamento * 0.06

print(f'Soma do faturamento: {soma_faturamento}')
print(f'Imposto à pagar (6%): {imposto_simples_nacional}')