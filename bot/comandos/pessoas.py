from telebot.async_telebot import AsyncTeleBot
from telebot.types import Message

from bot.buscas.pessoa import (
    msg_da_busca_da_pessoa_pelo_nome,
    msg_da_busca_da_sala,
    msg_da_busca_do_email,
)
from bot.telegram.comandos.comando import criar_comando
from bot.utils import check_args, enviar_msg


@criar_comando(
    nome="email",
    descricao="Qual é o email do(a)?",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: email [nome da pessoa]",
)
async def email(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    nome = " ".join(args)  # Nome da pessoa a ser buscada
    txt = msg_da_busca_do_email(nome)
    await bot.reply_to(msg, txt, parse_mode="HTML")


@criar_comando(
    nome="sala",
    descricao="Alguém sabe onde é a sala do(a)?",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: sala [nome da pessoa]",
)
async def sala(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    nome = " ".join(args)  # Nome da pessoa a ser buscada
    txt = msg_da_busca_da_sala(nome)
    await bot.reply_to(msg, txt, parse_mode="HTML")


@criar_comando(
    nome="pessoa",
    descricao="Informações do icmc/pessoas",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: pessoa [nome da pessoa]",
)
async def pessoa(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    nome = " ".join(args)  # Nome da pessoa a ser buscada
    txt = msg_da_busca_da_pessoa_pelo_nome(bot, msg.from_user.id, nome)
    await enviar_msg(bot, msg, txt)
