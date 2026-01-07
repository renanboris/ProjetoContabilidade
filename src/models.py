#Definição das Tabelas/Classes do Banco de Dados utilizando SQLAlchemy

from sqlalchemy import Column, Integer, Float, String, Date
from sqlalchemy.orm import declarative_base
from datetime import date

# Base para as classes do SQLAlchemy
Base = declarative_base()

class RegistroImposto(Base):
    """
    Representa a tabela 'impostos_calculados' no banco de dados.
    """
    __tablename__ = 'impostos_calculados'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    data_calculo = Column(Date, default=date.today)
    faturamento_total = Column(Float, nullable=False)
    imposto_calculado = Column(Float, nullable=False)
    aliquota_aplicada = Column(String(10), default="6%")

    def __repr__(self):
        return f"<RegistroImposto(faturamento={self.faturamento_total}, imposto={self.imposto_calculado})>"