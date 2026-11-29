import re

from telebot.async_telebot import AsyncTeleBot
from telebot.formatting import hlink
from telebot.types import LinkPreviewOptions as LinkPrev
from telebot.types import Message

from bot.telegram.botoes.msgbotao import MsgComBotoesDinamicos


async def enviar_msg(bot: AsyncTeleBot, msg: Message, txt: str | MsgComBotoesDinamicos) -> None:
    if isinstance(txt, MsgComBotoesDinamicos):
        await txt.enviar_primeira_mensagem(msg)
    else:
        await bot.reply_to(msg, txt, parse_mode="HTML", link_preview_options=LinkPrev(True))


# Checagem de argumentos
def check_args(args: list[str]) -> bool:
    return bool(args)


# Formatações


def formatar_email(email: str) -> str:
    return hlink(email, "mailto:" + email)


def formatar_sala(entrada: str) -> str:
    if not entrada or not isinstance(entrada, str):
        return None

    # Remove espaços extras nas pontas e a palavra "sala"
    texto = re.sub(r"^(?:sala|SALA)\s*", "", entrada.strip(), flags=re.IGNORECASE)

    # Padrão com separador (hífen, ponto, underline ou espaço)
    padrao_com_sep = r"^(\d+)[\s\-_.]+(\d+)[\s\-_.]*([a-zA-Z])?$"
    # Padrão sem separador
    padrao_sem_sep = r"^(\d+)(\d{3})[\s\-_.]*([a-zA-Z])?$"
    if not (match := re.match(padrao_com_sep, texto) or re.match(padrao_sem_sep, texto)):
        return None
    # Retorna os valores encontrados
    bloco, num, complemento = match.groups()
    return f"{bloco}-{num}{'' if not complemento else f' {complemento.upper()}'}"
