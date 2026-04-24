from fastapi import APIRouter,Request,Body,Header,Depends
from Banco_de_dados.db_execute import pegar_sessao
import json
from Models.models_poi import Poi_input,Poi_Output
from sqlalchemy import text
from sqlmodel import Session
from typing import Optional

router_poi = APIRouter(
    prefix="/poi",
    tags=["POI"]
)

@router_poi.post("/busca",summary="teste")
async def get_poi(body:Optional[Poi_Output] = None,sessao:Session=Depends(pegar_sessao)):
    params = {"nome":None,"x":None,"y":None,"id":None}
    query = text("""
            SELECT * FROM point_of_interest p where (p.nome like :nome  or :nome is null) and (p.x BETWEEN :x - 10 AND :x + 10 or :x is null) and (p.y BETWEEN :y - 10 AND :y + 10 or :y is null) and (p.id = :id or :id is null);
            """)
    if body:
        params = {"nome":body.nome,"x":body.x,"y":body.y,"id":body.id}
    dados = sessao.exec(statement=query,params=params)

    resultados = [dict(row._mapping) for row in dados]
    
    return {"Resultados":resultados}

@router_poi.post("/",summary="Criando Ponto de Interesse")
async def cria_poi(body:Poi_input,sessao:Session=Depends(pegar_sessao)):

    query = text("""
            INSERT INTO point_of_interest VALUES(:nome,:x,:y,Null)
            """)
    
    params = {"nome":body.nome,"x":body.x,"y":body.y}
    
    resposta = sessao.exec(statement=query,params=params or ())
    sessao.commit()
    return json.dumps({"Erro":"Ja cadastrado"},indent=4)