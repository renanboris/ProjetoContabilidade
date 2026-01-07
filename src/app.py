import os
import shutil
from fastapi import FastAPI, Request, File, UploadFile
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

# Importando SUAS lógicas antigas (Reuso de código!)
from services import processar_faturamento
from repository import inicializar_banco, salvar_calculo

app = FastAPI()

# Configurando a pasta de templates
templates = Jinja2Templates(directory="templates")

# Garante que o banco existe ao iniciar
inicializar_banco()

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """
    Rota da Página Inicial. Apenas mostra o formulário vazio.
    """
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/upload", response_class=HTMLResponse)
def processar_upload(request: Request, arquivo: UploadFile = File(...)):
    """
    Rota que recebe o arquivo, processa e devolve a tela com números.
    """
    try:
        # 1. Salvar o arquivo que veio da internet na pasta 'input'
        caminho_input = os.path.join("input", arquivo.filename)
        
        # Cria a pasta input se não existir (segurança)
        os.makedirs("input", exist_ok=True)

        with open(caminho_input, "wb") as buffer:
            shutil.copyfileobj(arquivo.file, buffer)

        # 2. Usar sua lógica existente (Services)
        faturamento, imposto = processar_faturamento(caminho_input)

        # 3. Salvar no Banco (Repository)
        salvar_calculo(faturamento, imposto)

        # 4. Formatar para dinheiro brasileiro (ex: 1.000,00)
        fat_formatado = f"{faturamento:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        imp_formatado = f"{imposto:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

        # 5. Devolver a página preenchida
        return templates.TemplateResponse("index.html", {
            "request": request,
            "resultado": True,
            "nome_arquivo": arquivo.filename,
            "faturamento": fat_formatado,
            "imposto": imp_formatado
        })

    except Exception as e:
        # Se der erro, devolve a página com o aviso vermelho
        return templates.TemplateResponse("index.html", {
            "request": request,
            "erro": f"Ocorreu um erro: {str(e)}"
        })
    
# --- NOVO: Endpoint de API (Para máquinas/sistemas) ---
@app.post("/api/processar")
async def api_processar_contabilidade(arquivo: UploadFile = File(...)):
    """
    Recebe um CSV via API e retorna JSON com os cálculos.
    Ideal para integração com Mobile ou Frontend React/Vue.
    """
    try:
        # 1. Salvar arquivo temporariamente (Mesma lógica)
        caminho_input = os.path.join("input", f"api_{arquivo.filename}")
        os.makedirs("input", exist_ok=True)
        
        with open(caminho_input, "wb") as buffer:
            shutil.copyfileobj(arquivo.file, buffer)

        # 2. Processar (Reuso total da lógica!)
        faturamento, imposto = processar_faturamento(caminho_input)
        
        # 3. Salvar no Banco
        salvar_calculo(faturamento, imposto)

        # 4. RETORNO JSON (Isso é o que caracteriza uma API REST)
        return {
            "status": "sucesso",
            "arquivo": arquivo.filename,
            "dados": {
                "faturamento_total": faturamento,
                "imposto_das": imposto,
                "aliquota_utilizada": "6%"
            },
            "mensagem": "Cálculo realizado e salvo no banco de dados."
        }

    except Exception as e:
        # Em API, retornamos erro com status code (mas aqui simplificamos retornando o erro no JSON)
        return {
            "status": "erro",
            "mensagem": str(e)
        }

# Dica para rodar direto pelo play do VS Code (opcional)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)