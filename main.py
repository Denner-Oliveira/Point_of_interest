from fastapi import FastAPI
import json
# main.py
from Banco_de_dados.db import engine
from Models.models_poi import Poi_Model

Poi_Model.metadata.create_all(engine)

app = FastAPI()

from Rotas.router_poi import router_poi

app.include_router(router_poi)