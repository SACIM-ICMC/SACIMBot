from telebot.async_telebot import AsyncTeleBot
from telebot.types import Message

from bot.buscas.disciplina import (
    msg_da_busca_da_disciplina_pelo_cod,
    msg_da_busca_da_disciplina_pelo_nome,
    msg_da_busca_das_aulas_pelo_nome,
)
from bot.telegram.comandos.comando import criar_comando
from bot.textos.disciplinas import TxtOfc
from bot.utils import check_args, enviar_msg
from constantes import SIGLAS_DEPTOS, URLICMC
from scraper.utils import extrair_pagina


@criar_comando(
    nome="disc",
    descricao="Busca uma disciplina pelo código",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: disc [código]",
)
async def disccod(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    codigo = args[0].upper()
    txt = msg_da_busca_da_disciplina_pelo_cod(bot, msg.from_user.id, codigo)
    await enviar_msg(bot, msg, txt)


@criar_comando(
    nome="nomedisc",
    descricao="Busca uma disciplina pelo nome",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: nomedisc [nome]",
)
async def discnome(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    nome = " ".join(args)  # Nome da disciplina a ser buscada
    txt = msg_da_busca_da_disciplina_pelo_nome(bot, msg.from_user.id, nome)
    await enviar_msg(bot, msg, txt)


@criar_comando(
    nome="aulas",
    descricao="Aulas de um docente",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: aulas [nome]",
)
async def aulas(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    nome = " ".join(args)  # Nome do docente a ser buscado
    txt = msg_da_busca_das_aulas_pelo_nome(bot, msg.from_user.id, nome)
    await enviar_msg(bot, msg, txt)


"""
Desativado como comando: migrar para um scrapper

@criar_comando(
    nome="oferecimento",
    descricao="Oferecimento das matérias de um departamento",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: oferecimento [departamento]",
)
async def oferecimento(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
    departamento = " ".join(args).upper()

    if departamento not in SIGLAS_DEPTOS:
        await bot.reply_to(msg, TxtOfc.SIGLA_INVALIDA, parse_mode="HTML")
        return

    soup = extrair_pagina(URLICMC.OFERECIMENTOS_ICMC)

    oferecimento_dpto = []

    for a in soup.select("a"):
        if (
            "Disciplinas de código" in a.text
            and (link_dpto := a.get("href"))
            and departamento in a.text.upper()
        ):
            oferecimento_dpto.append(link_dpto)

    await bot.reply_to(
        msg,
        TxtOfc.OFERECIMENTO(departamento, oferecimento_dpto),
        parse_mode="HTML",
    )
"""
