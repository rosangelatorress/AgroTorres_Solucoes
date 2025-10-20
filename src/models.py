from sqlalchemy import Column, Integer, String, Numeric, BigInteger
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Safra(Base):
    __tablename__ = "safra"

    id = Column(Integer, primary_key=True, index=True)
    ano_agricola = Column(String)
    descricao_safra = Column(String)
    uf = Column(String)
    produto = Column(String)
    id_produto = Column(BigInteger)
    area_plantada_mil_hectares = Column(Numeric)
    produtividade_ton_por_hectare = Column(Numeric)
    producao_mil_toneladas = Column(Numeric)