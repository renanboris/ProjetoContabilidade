# Desafio Técnico - Processador de Contabilidade Digital

Este projeto é uma solução fullstack para processamento de transações financeiras, cálculo de impostos (Simples Nacional) e persistência de dados.

O objetivo foi criar uma arquitetura desacoplada, testável e escalável, simulando um ambiente de produção real.

## 🛠 Tech Stack

- **Python 3.1x**
- **Pandas:** Manipulação de dados e cálculos vetoriais.
- **SQLAlchemy:** ORM para abstração de banco de dados e segurança.
- **SQLite:** Banco de dados relacional (serverless).
- **Pytest:** Testes unitários.

---

## 🚀 Como Executar o Projeto

Siga os passos abaixo para rodar a aplicação no seu ambiente local.

### 1. Preparação do Ambiente

Certifique-se de ter o Python instalado.

```bash
# 1. Clone ou extraia o projeto na sua máquina
cd desafio_contabil

# 2. Crie o ambiente virtual (Recomendado)
python -m venv .venv

# 3. Ative o ambiente:
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 4. Instale as dependências
pip install -r requirements.txt
```

### 2. Execução
Para processar o arquivo transacoes.csv localizado na pasta input/ e salvar no banco:

```bash
python main.py
```

### 3. Execução dos Testes
Para validar a lógica de cálculo de impostos isoladamente:

```bash
pytest
``` 

## 🏗 Arquitetura e Decisões Técnicas

O projeto foi estruturado seguindo o princípio de Separação de Responsabilidades (SoC), evitando o anti-pattern "God Script" (tudo no main).

## Estrutura de Arquivos

- **models.py (Camada de Dados)**  
  Define a estrutura da tabela `impostos_calculados` usando **SQLAlchemy**.  
  Serve como documentação viva do esquema do banco.

- **repository.py (Camada de Persistência)**  
  Implementa o padrão **Repository**.  
  É o único ponto do código que se comunica com o banco de dados.  
  Isso facilita migrações futuras (ex: trocar **SQLite** por **PostgreSQL**) sem quebrar a regra de negócio.

- **services.py (Camada de Negócio)**  
  Contém a inteligência do sistema.  
  Utiliza **Pandas** para processar o CSV e aplicar a alíquota de **6%**.  
  É uma função pura, sem efeitos colaterais de banco de dados, o que a torna **100% testável**.

- **main.py (Orquestrador)**  
  Ponto de entrada da aplicação.  
  Gerencia o fluxo: **Inicializar Banco → Ler Arquivo → Processar → Salvar**.  
  Também centraliza o tratamento de exceções (**Error Handling**).

## 🔮 Melhorias Futuras (Roadmap)

Se houvesse mais tempo disponível, as seguintes melhorias seriam implementadas para elevar o nível da aplicação:

- **API REST (FastAPI)**  
  Criar um endpoint `POST /upload` para receber o CSV via API, em vez de ler a partir de uma pasta local.

- **Docker**  
  Containerizar a aplicação para garantir que ela rode da mesma forma em qualquer máquina.

- **Validação de Schema**  
  Utilizar **Pydantic** para validar se o CSV de entrada possui as colunas corretas antes do processamento.

- **Logs Estruturados**  
  Substituir `print` pela biblioteca **logging** para um monitoramento mais profissional.


