#Onde fazer os SELECTs e INSERTs
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, RegistroImposto

# Configuração do Banco (SQLite)
# Em um projeto real, a string de conexão viria de variáveis de ambiente
DB_URL = "sqlite:///contabilidade.db"
engine = create_engine(DB_URL)
SessionLocal = sessionmaker(bind=engine)

def inicializar_banco():
    """Cria as tabelas se não existirem."""
    Base.metadata.create_all(engine)

def salvar_calculo(faturamento: float, imposto: float):
    """Salva o resultado do cálculo no banco de dados."""
    session = SessionLocal()
    try:
        novo_registro = RegistroImposto(
            faturamento_total=faturamento,
            imposto_calculado=imposto
        )
        session.add(novo_registro)
        session.commit()
        session.refresh(novo_registro)
        print(f"✅ [DB] Registro salvo com ID: {novo_registro.id}")
    except Exception as e:
        session.rollback()
        print(f"❌ [DB] Erro ao salvar: {e}")
    finally:
        session.close()