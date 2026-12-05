import datetime
from dataclasses import dataclass
from model.stazione import Stazione


@dataclass
class Tratta:
    id: int
    id_stazione1: Stazione # Object Relational Mapping (ORM), invece di memorizzare l'id della stazione, memorizzo direttamente l'oggetto Stazione
    id_stazione2: Stazione
    distanza: float
    tipo: str
    durata: datetime.timedelta
    anno: int