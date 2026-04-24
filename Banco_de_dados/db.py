from sqlalchemy import create_engine

engine = create_engine("sqlite+pysqlite:///Banco_de_dados/point_of_interest.db", echo=True)

with engine.connect() as conn:
    # cursor = conn.execute()
    print("Conexao Realizada!")