from dataclasses import dataclass
from enum import StrEnum
from typing import ClassVar

from bot.telegram.botoes.tipos import (
    CtrlResultado,
    ItemMenu,
    TipoCallback,
    TipoCallbackBotao,
    TipoResultado,
)


# Verifica se uma str é membro de um determinado enum e a retorna
def obter_membro_do_str_enum(termo: str, enum: type[StrEnum]) -> str | None:
    try:
        return enum(termo).value
    except ValueError:
        return None


@dataclass(frozen=True)
class Callback:
    tipo_cb: ClassVar[TipoCallback]


@dataclass(frozen=True)
class CallbackBotao(Callback):
    tipo_cb_botao: TipoCallbackBotao
    ident_msg: str = ""
    acao: str = ""
    arg: str = ""
    # Estáticos
    tipo_cb: ClassVar[TipoCallback] = TipoCallback.BOTAO

    @staticmethod
    def eh_cb_botao(data: str) -> bool:
        return data.startswith(TipoCallback.BOTAO.value + ":")

    @classmethod
    def parse(cls, data: str) -> "CallbackBotao | None":
        partes = data.split(":")

        # Verifica se é callback de botão
        if len(partes) < 2 or partes[0] != cls.tipo_cb.value:
            return None

        tipo = partes[1]
        args = partes[2:]
        # Verifica se o tipo do callback de botão é válido
        match tipo:
            case TipoCallbackBotao.NOP.value:
                return CallbackBotao(tipo) if len(args) == 0 else None

            case TipoCallbackBotao.CTRL.value:
                if len(args) != 2:
                    return None
                ctrl = obter_membro_do_str_enum(args[1], CtrlResultado)
                return None if ctrl is None else CallbackBotao(tipo, args[0], ctrl)

            case TipoCallbackBotao.RES.value:
                if len(args) != 3:
                    return None
                res = obter_membro_do_str_enum(args[1], TipoResultado)
                return None if res is None else CallbackBotao(tipo, args[0], res, args[2])

            case TipoCallbackBotao.MENU.value:
                if len(args) != 2:
                    return None
                menu = obter_membro_do_str_enum(args[1], ItemMenu)
                return None if menu is None else CallbackBotao(tipo, args[0], menu)

        return None


class CallbackData:
    @staticmethod
    def nop() -> str:
        return f"{TipoCallback.BOTAO.value}:{TipoCallbackBotao.NOP.value}"

    @staticmethod
    def ctrl_resultado(ident_msg: str, acao: CtrlResultado) -> str:
        return f"{TipoCallback.BOTAO.value}:{TipoCallbackBotao.CTRL.value}:{ident_msg}:{acao}"

    @staticmethod
    def tipo_resultado(ident_msg: str, tipo_res: TipoResultado, arg: str) -> str:
        return (
            f"{TipoCallback.BOTAO.value}:{TipoCallbackBotao.RES.value}:{ident_msg}:{tipo_res}:{arg}"
        )

    @staticmethod
    def item_menu(ident_msg: str, item_menu: ItemMenu) -> str:
        return f"{TipoCallback.BOTAO.value}:{TipoCallbackBotao.MENU.value}:{ident_msg}:{item_menu}"
