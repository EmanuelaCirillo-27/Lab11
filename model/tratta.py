import datetime
from dataclasses import dataclass
from model.stazione import Stazione


@dataclass
class Tratta:
    id: int
    id_stazione1: Stazione
    id_stazione2: Stazione
    distanza: float
    tipo: str
    durata: datetime.timedelta
    anno: int