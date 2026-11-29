from dataclasses import dataclass, field
from math import ceil

from bot.telegram.botoes.tipos import CtrlResultado, TipoResultado


@dataclass
class Resultado:
    nome_item: str  # O nome a aparecer na lista
    id_item: str


@dataclass
class ListaDeResultados:
    lista: list[Resultado]
    tipo_res: TipoResultado
    item_por_pg: int

    pg_atual: int = field(default=0, init=False)
    nro_pgs: int = field(init=False)

    @property
    def inicio(self) -> int:
        return self.pg_atual * self.item_por_pg

    @property
    def fim(self) -> int:
        return min(self.inicio + self.item_por_pg, len(self.lista))

    def __post_init__(self) -> None:
        # Garante as condições
        if not self.lista:
            raise ValueError("A lista não pode ser vazia!")
        if self.item_por_pg <= 0:
            raise ValueError("item_por_pg tem que ser maior que 0!")
        # Definições
        self.nro_pgs = ceil(len(self.lista) / self.item_por_pg)

    def mover_pagina(self, acao: CtrlResultado) -> bool:
        match acao:
            case CtrlResultado.PROXIMA:
                nova_pg = min(self.pg_atual + 1, self.nro_pgs - 1)
            case CtrlResultado.ANTERIOR:
                nova_pg = max(self.pg_atual - 1, 0)
            case CtrlResultado.PRIMEIRA:
                nova_pg = 0
            case CtrlResultado.ULTIMA:
                nova_pg = self.nro_pgs - 1

        # Verifica a viabilidade de mudar
        if nova_pg == self.pg_atual:
            return False
        self.pg_atual = nova_pg
        return True
