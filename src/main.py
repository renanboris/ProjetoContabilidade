import os
import sys

# Importações dos nossos módulos
from repository import inicializar_banco, salvar_calculo
from services import processar_faturamento

def main():
    print("--- INICIANDO SISTEMA CONTÁBIL ---")

    # 1. Setup do Banco de Dados
    inicializar_banco()

    # Passo A: Pega onde o main.py está (pasta src)
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    
    # Passo B: Sobe um nível para achar a Raiz (DESAFIO_CONTABIL)
    raiz_projeto = os.path.dirname(diretorio_atual)
    
    # Passo C: Monta o caminho correto apontando para input na raiz
    arquivo_entrada = os.path.join(raiz_projeto, "input", "transacoes.csv")


    try:
        # 3. Execução da Lógica de Negócio (Service)
        print(f"📂 Lendo arquivo: {arquivo_entrada}")
        faturamento, imposto = processar_faturamento(arquivo_entrada)

        # 4. Exibição dos Resultados
        print("-" * 30)
        print(f"💰 Faturamento Total: R$ {faturamento:,.2f}")
        print(f"💸 Imposto a Pagar:   R$ {imposto:,.2f}")
        print("-" * 30)

        # 5. Persistência (Repository)
        print("💾 Salvando no banco de dados...")
        salvar_calculo(faturamento, imposto)

    except FileNotFoundError:
        print("❌ Erro: Arquivo de entrada não encontrado. Verifique a pasta 'input'.")
    except Exception as e:
        print(f"❌ Erro Crítico: {e}")

if __name__ == "__main__":
    main()