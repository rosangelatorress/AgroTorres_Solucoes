from fastapi import FastAPI

# cria uma instância da aplicação FastAPI
app = FastAPI(
    title="AgroTorres Soluções API",
    version="1.0.0",
    description="Uma API para consulta de dados históricos de safras da Conab."
)

@app.get("/")
def read_root():
    """
    Endpoint raiz que retorna uma mensagem de boas-vindas.
    """
    return {"message": "Bem-vindo à API de Dados de Safra da AgroTorres Soluções!"} 