from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models
from . import schemas
from .database import SessionLocal, engine


# cria as tabelas no banco de dados (se não existirem)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AgroTorres Soluções API",
    version="1.0.0",
    descruption="Uma API para conculta de dados históricos de safras da Conab."
)

# função para obter uma sessão do banco de dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    """
    Endpoint raiz que retorna uma mensagem de boas_vindas.
    """
    return {"mensagem": "Bem-vindo à API de dados de Safra da AgroTorrees Soluções!"}

@app.get("/safra", response_model=list[schemas.Safra])
def read_safra_data(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retorna os registros da safra do banco de dados com paginação.
    """
    safra_data = db.query(models.Safra).offset(skip).limit(limit).all()
    return safra_data