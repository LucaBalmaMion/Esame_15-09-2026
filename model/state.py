from dataclasses import dataclass


@dataclass
class State:
    nome:str
    numero_voli_partiti:int

    def __hash__(self) -> int:
        return hash(self.nome)