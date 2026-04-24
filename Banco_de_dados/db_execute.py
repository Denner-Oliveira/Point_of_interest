from Banco_de_dados.db import engine
from sqlmodel import Session

def pegar_sessao():
    with Session(engine) as session:
        yield session