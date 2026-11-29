from enum import StrEnum, auto


# Enums de string com inicialização automática
class EnumCodigo(StrEnum):
    @staticmethod
    def _generate_next_value_(name: str, start: str, count: str, last_values: list[str]) -> str:
        return str(count + 1)


class TipoCallback(EnumCodigo):
    BOTAO = auto()


class TipoCallbackBotao(EnumCodigo):
    NOP = auto()
    RES = auto()
    CTRL = auto()
    MENU = auto()


class CtrlResultado(EnumCodigo):
    PRIMEIRA = auto()
    ANTERIOR = auto()
    PROXIMA = auto()
    ULTIMA = auto()


class TipoResultado(EnumCodigo):
    PESSOA = auto()
    DISCIPLINA = auto()
    HORARIOS = auto()
    PESQUISA = auto()
    COMISSAO = auto()


NOMES_ENTIDADES = {
    TipoResultado.PESSOA: "pessoas",
    TipoResultado.PESQUISA: "pesquisas",
    TipoResultado.DISCIPLINA: "disciplinas",
    TipoResultado.HORARIOS: "docentes",
    TipoResultado.COMISSAO: "comissões",
}


class ItemMenu(EnumCodigo):
    # Pessoas
    CAPA_PESSOA = auto()
    HORARIOS = auto()
    # Disciplinas
    CAPA_DISC = auto()
    EMENTA = auto()
    AVALIACAO = auto()
    BIBLIOGRAFIA = auto()
    EXTENSAO = auto()
    REQUISITOS = auto()
    OFERECIMENTOS = auto()
    # Pesquisa
    CAPA_PESQ = auto()
    LINHAS = auto()
