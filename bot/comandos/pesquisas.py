from telebot.async_telebot import AsyncTeleBot
from telebot.types import Message

from bot.buscas.pesquisa import msg_da_busca_da_pesquisa_pelo_nome
from bot.telegram.comandos.comando import criar_comando
from bot.utils import check_args, enviar_msg


@criar_comando(
    nome="pesquisa",
    descricao="Pesquisas do ICMC",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: pesquisa [área de pesquisa]",
)
async def pesquisa(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    nome = " ".join(args)  # Nome da pesquisa a ser buscada
    txt = msg_da_busca_da_pesquisa_pelo_nome(bot, msg.from_user.id, nome)
    await enviar_msg(bot, msg, txt)
