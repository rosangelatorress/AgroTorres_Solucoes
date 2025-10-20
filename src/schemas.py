from pydantic import BaseModel
from decimal import Decimal

class SafraBase(BaseModel):
    ano_agricola: str
    descricao_safra: str
    uf: str
    produto: str
    id_produto: int
    area_plantada_mil_hectares: Decimal
    produtividade_ton_por_hectare: Decimal
    producao_mil_toneladas: Decimal

class Safra(SafraBase):
    id: int

    class Config:
        from_attributes = True