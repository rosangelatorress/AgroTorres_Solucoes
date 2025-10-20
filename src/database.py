from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv


# carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# obtém a senha do banco de dados a partir das variáveis de ambiente
db_password = os.getenv("DB_PASSWORD")

# define a string de conexão com o banco de dados
DATABASE_URL = f"postgresql://postgres:{db_password}@localhost:5432/agrotorres_db"

# cria a "engine" de conexão do SQLAlchemy
engine = create_engine(DATABASE_URL)

# cria sessões que serão usadas para interagir com o banco de dados
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

