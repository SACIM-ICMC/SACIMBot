import json

from telebot.async_telebot import AsyncTeleBot
from telebot.types import Message

from bot.telegram.comandos.comando import (
    criar_comando,
    criar_comando_arquivo,
    criar_comando_estatico,
)
from bot.textos.estaticos import TxtArquivos, TxtInfos, TxtSACIM
from constantes import Caminhos
from entidades.changelog import Versao

criar_comando_estatico("biblio", "Sobre a Biblioteca Achille Bassi", TxtInfos.BIBLIO)
criar_comando_estatico("cartilha", "Cartilhas SACIM 2026", TxtInfos.CARTILHAS)
criar_comando_estatico("eduroam", "Como configurar a eduroam", TxtInfos.EDUROAM)
criar_comando_estatico("grad", "Serviço de Graduação", TxtInfos.GRAD)
criar_comando_estatico("hino", "Hino do CAASO", TxtSACIM.HINO)
criar_comando_estatico("invites", "Links de grupos do Telegram", TxtSACIM.INVITES, ["invite"])
criar_comando_estatico("museu", "Sobre o Museu de Computação", TxtInfos.MUSEU)
criar_comando_estatico("printer", "Como imprimir na Pró-Aluno", TxtInfos.PRINTER)
criar_comando_estatico("redes", "Redes da SACIM", TxtSACIM.REDES)
criar_comando_estatico("repo", "Repositório do Bot", TxtSACIM.REPO, ["github"])
criar_comando_estatico("reservas", "Como reservar salas", TxtInfos.RESERVAS)
criar_comando_estatico("vpn", "Como configurar a VPN USP", TxtInfos.VPN)


@criar_comando("versoes", "Versões do Bot", ["changelog"])
async def versoes(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
    with open(Caminhos.CHANGELOG, "rb") as clog:
        versoes = [Versao(**v) for v in json.loads(clog.read())]
        await bot.send_message(msg.chat.id, TxtSACIM.VERSOES(versoes), parse_mode="HTML")


# Comandos que enviam o banner (logo)


@criar_comando("start", "Sobre o Bot", ["sobre", "about"])
async def start(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
    with open(Caminhos.LOGO, "rb") as logo:
        await bot.send_photo(msg.chat.id, logo, caption=TxtSACIM.START, parse_mode="HTML")


@criar_comando("help", "Sobre os Comandos", ["ajuda"])
async def ajuda(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
    with open(Caminhos.LOGO, "rb") as logo:
        await bot.send_photo(msg.chat.id, logo)
        await bot.send_message(msg.chat.id, TxtSACIM.HELP, parse_mode="HTML")


# Envio de arquivos

criar_comando_arquivo(
    "cal2026", "Calendário Escolar 2026", [Caminhos.A_CAL_2026], TxtArquivos.CALENDARIO(2026)
)
criar_comando_arquivo(
    "cal2027", "Calendário Escolar 2027", [Caminhos.A_CAL_2027], TxtArquivos.CALENDARIO(2027)
)
criar_comando_arquivo(
    "matriculas", "Informativo de matrículas", [Caminhos.A_MATRICULAS], TxtArquivos.MATRICULAS
)
criar_comando_arquivo(
    "equiv", "Tabela de equivalências", [Caminhos.A_EQUIV], TxtArquivos.EQUIVALENCIA
)
criar_comando_arquivo(
    "oferecimentos",
    "Oferecimentos do ICMC",
    [
        Caminhos.OFERECS_OUTROS2027_1,
        Caminhos.OFERECS_SCC2027_1,
        Caminhos.OFERECS_SSC2027_1,
        Caminhos.OFERECS_SMA2027_1,
        Caminhos.OFERECS_SME2027_1,
    ],
    TxtArquivos.OFERECIMENTOS,
)
