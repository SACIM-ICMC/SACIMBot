from abc import ABC, abstractmethod
from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from telebot.async_telebot import AsyncTeleBot
from telebot.types import BotCommand, LinkPreviewOptions, Message, InputMediaDocument

COMANDOS_BOT: list[BotCommand] = []  # Lista de BotCommand para serem adicionados ao bot
COMANDOS_FUNCS: dict[str, "Comando"] = {}  # Dicionário de funções

# Tipagem da função passada como argumento no decorador
FuncaoComando = Callable[[Message, AsyncTeleBot, list[str]], Awaitable[None]]


@dataclass
class Comando(ABC):
    # Execução do comando
    @abstractmethod
    async def executar(self, msg: Message, bot: AsyncTeleBot, args: list[str]) -> None: ...


# Comandos para mandar apenas mensagens já prontas
@dataclass
class ComandoEstatico(Comando):
    texto: str

    async def executar(self, msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
        await bot.reply_to(
            msg,
            self.texto,
            parse_mode="HTML",
            link_preview_options=LinkPreviewOptions(True),
        )


# Comandos para mandar arquivos já preparados
@dataclass
class ComandoArquivo(Comando):
    caminhos: list[str]
    legenda: str

    async def executar(self, msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
        if len(self.caminhos) == 1:
            with open(self.caminhos[0], "rb") as doc:
                await bot.send_document(msg.chat.id, doc, caption=self.legenda, parse_mode="HTML")
        else:
            media = []
            for caminho in self.caminhos:
                media.append(InputMediaDocument(open(caminho, "rb")))
            await bot.send_media_group(msg.chat.id, media)
            await bot.send_message(msg.chat.id, self.legenda, parse_mode="HTML")


# Comandos que executam funções mais elaboradas
@dataclass
class ComandoFuncao(Comando):
    funcao: FuncaoComando
    validador: Callable[[list[str]], bool] | None = None
    msg_erro: str | None = None

    def __post_init__(self) -> None:
        if self.validador and not self.msg_erro:
            raise ValueError("Um comando com validador precisa de msg_erro!")

    async def executar(self, msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
        if self.validador and not self.validador(args):
            await bot.reply_to(msg, self.msg_erro, parse_mode="HTML")
            return
        await self.funcao(msg, bot, args)


# Função para inserir um comando no bot
def registrar_comando(comando: Comando, nome: str, desc: str, alias: list[str] | None) -> None:
    nomes = (nome, *(alias or ()))
    for n in nomes:
        if n in COMANDOS_FUNCS:
            raise ValueError(f"O comando '{n}' já está registrado!")

    # Insere apenas o nome principal na lista de comandos do bot
    COMANDOS_BOT.append(BotCommand(nome, desc))
    for n in nomes:
        # Insere no dicionário de funções
        COMANDOS_FUNCS[n] = comando


# CRIADORES


def criar_comando_estatico(
    nome: str, descricao: str, texto: str, alias: list[str] | None = None
) -> None:
    registrar_comando(ComandoEstatico(texto), nome, descricao, alias)


def criar_comando_arquivo(
    nome: str, descricao: str, caminhos: list[str], legenda: str, alias: list[str] | None = None
) -> None:
    registrar_comando(ComandoArquivo(caminhos, legenda), nome, descricao, alias)


def criar_comando(
    nome: str,  # Nome do comando
    descricao: str,  # Descrição do comando a aparecer no menu do bot
    alias: list[str] | None = None,  # Lista de comandos equivalentes
    validador: Callable[[list[str]], None] | None = None,
    msg_erro: str | None = None,
) -> Callable[[FuncaoComando], FuncaoComando]:
    # Decorador da função
    def decorador(funcao: FuncaoComando) -> FuncaoComando:
        registrar_comando(ComandoFuncao(funcao, validador, msg_erro), nome, descricao, alias)
        return funcao

    return decorador
