import secrets
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime

from telebot.async_telebot import AsyncTeleBot
from telebot.types import InlineKeyboardMarkup, LinkPreviewOptions, Message

from bot.telegram.botoes.botao import gerar_botoes_da_msg_lista, gerar_botoes_da_msg_menu
from bot.telegram.botoes.menu import Menu
from bot.telegram.botoes.resultados import ListaDeResultados, Resultado
from bot.telegram.botoes.tipos import NOMES_ENTIDADES, ItemMenu, TipoResultado
from bot.textos.resultados import TxtResDeBusca
from bot.textos.utils import TXT_DICA_MENU_NAVEGACAO

MSGS_COM_BOTOES_DINAMICOS: dict[str, "MsgComBotoesDinamicos"] = {}

CAMPOS_MSG = {"link_preview_options": LinkPreviewOptions(is_disabled=True), "parse_mode": "HTML"}


# Gera um identificador de 8 chars para uma mensagem com botões
def gerar_ident_msg() -> str:
    while True:
        ident_msg = secrets.token_hex(4)
        if ident_msg not in MSGS_COM_BOTOES_DINAMICOS:
            return ident_msg


# Classe principal, que gerencia uma mensagem com botões
@dataclass
class MsgComBotoesDinamicos(ABC):
    bot: AsyncTeleBot
    id_usuario: int
    # Campos posteriormente definidos
    msg: Message = field(init=False)
    # Campos estáticos
    data_criacao: datetime = field(init=False, default_factory=datetime.now)
    ident_msg: str = field(init=False, default_factory=gerar_ident_msg)

    # Envia a mensagem pela primeira vez e a atribui à classe
    async def enviar_primeira_mensagem(self, destino: Message | int) -> None:
        texto, botoes = self.renderizar()
        if isinstance(destino, Message):
            self.msg = await self.bot.reply_to(destino, texto, reply_markup=botoes, **CAMPOS_MSG)
        else:
            self.msg = await self.bot.send_message(
                destino, texto, reply_markup=botoes, **CAMPOS_MSG
            )
        # Inserção no dicionário
        MSGS_COM_BOTOES_DINAMICOS[self.ident_msg] = self

    # A ser chamado pelo handler do callback para executar algo com base no clique
    async def executar_acao(self, acao: str) -> None:
        # Telegram não deixa editar mensagem se manter o mesmo texto e botões
        if self.mudar(acao):
            texto, botoes = self.renderizar()
            await self.bot.edit_message_text(
                texto, self.msg.chat.id, self.msg.id, reply_markup=botoes, **CAMPOS_MSG
            )

    # Remove a mensagem do dicionário
    async def finalizar(self) -> None:
        MSGS_COM_BOTOES_DINAMICOS.pop(self.ident_msg, None)

    # Renderiza o texto e botões da mensagem e retorna
    @abstractmethod
    def renderizar(self) -> tuple[str, InlineKeyboardMarkup]: ...

    # Realiza a mudança do conteúdo e retorna True se conseguiu
    @abstractmethod
    def mudar(self, acao: str) -> bool: ...


@dataclass
class MsgMenu(MsgComBotoesDinamicos):
    paginas: dict[ItemMenu, str]
    menu: Menu = field(init=False)

    def __post_init__(self) -> None:
        self.menu = Menu(tuple(self.paginas))

    def renderizar(self) -> tuple[str, InlineKeyboardMarkup]:
        texto = self.paginas[self.menu.menu_atual] + TXT_DICA_MENU_NAVEGACAO
        botoes = gerar_botoes_da_msg_menu(self.menu, self.ident_msg)
        return texto, botoes

    def mudar(self, acao: str) -> bool:
        return self.menu.mudar_menu(acao)


@dataclass
class MsgListaDeResultados(MsgComBotoesDinamicos):
    lista: list[Resultado]
    termo_buscado: str
    tipo_res: TipoResultado
    item_por_pg: int = 5

    res: ListaDeResultados = field(init=False)
    nome_entidade: str = field(init=False)

    def __post_init__(self) -> None:
        # Inicializações
        self.res = ListaDeResultados(self.lista, self.tipo_res, self.item_por_pg)
        self.nome_entidade = NOMES_ENTIDADES[self.tipo_res]

    def renderizar(self) -> tuple[str, InlineKeyboardMarkup]:
        texto = TxtResDeBusca.LISTA(self.res, self.termo_buscado, self.nome_entidade)
        botoes = gerar_botoes_da_msg_lista(self.res, self.ident_msg, self.tipo_res)
        return texto, botoes

    def mudar(self, acao: str) -> bool:
        return self.res.mover_pagina(acao)

    async def finalizar(self) -> None:
        # Retira do dicionário e apaga a mensagem
        await super().finalizar()
        await self.bot.delete_message(self.msg.chat.id, self.msg.id)
