from sqlmodel import SQLModel, Field
from typing import Optional

class Poi_Base(SQLModel):
    nome: str = Field(max_length=50)
    x: int
    y: int

class Poi_Model(Poi_Base, table=True):
    __tablename__ = "point_of_interest"

    id: Optional[int] = Field(default=None, primary_key=True)

class Poi_input(Poi_Base):
    pass

class Poi_Output(Poi_Base):
    id: Optional[int] = None
    nome: Optional[str] = None
    x: int
    y: int