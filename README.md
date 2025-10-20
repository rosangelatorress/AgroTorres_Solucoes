# Projeto AgroTorres Soluções - API de Dados de Safra

Este projeto é uma solução de engenharia de dados de ponta a ponta que visa resolver o desafio de acessar os dados públicos de safra da Conab de forma centralizada e programática.

## 1. Problema e Objetivo

* **Problema:** Os dados públicos de safra da Conab são valiosos, mas disponibilizados em formatos brutos (.txt) que dificultam o consumo direto por outras aplicações.
* **Objetivo:** Construir um pipeline de dados ETL automatizado para coletar, limpar e armazenar esses dados em um formato estruturado.
* **Resultado Esperado:** Uma API pública que sirva os dados históricos de safra de forma simples e documentada.

## 2. Arquitetura da Solução

O fluxo de dados segue a seguinte arquitetura:

![Arquitetura da Solução](assets/arquitetura.png)  

* **Fonte de Dados:** Arquivo de texto (`.txt`) da Série Histórica de Grãos da Conab.
* **Processamento ETL:** Um script em Python com Pandas e SQLAlchemy.
* **Armazenamento:** Banco de dados PostgreSQL.
* **Acesso:** API REST construída com FastAPI.
* **Infraestrutura:** A aplicação é containerizada com Docker e implantada na nuvem com o Render.

## 3. Ferramentas Utilizadas

* **Linguagem:** Python
* **Bibliotecas:** Pandas, SQLAlchemy, FastAPI, Psycopg2, python-dotenv
* **Banco de Dados:** PostgreSQL
* **Containerização:** Docker
* **Implantação:** Render

## 4. Modelagem de Dados

A tabela principal no PostgreSQL foi modelada da seguinte forma para armazenar os dados de forma limpa e estruturada:

```sql
CREATE TABLE safra (
    id SERIAL PRIMARY KEY,
    ano_agricola VARCHAR(10),
    descricao_safra VARCHAR(255),
    uf VARCHAR(2),
    produto VARCHAR(255),
    id_produto BIGINT,
    area_plantada_mil_hectares NUMERIC(15, 3),
    produtividade_ton_por_hectare NUMERIC(15, 3),
    producao_mil_toneladas NUMERIC(15, 3)
);