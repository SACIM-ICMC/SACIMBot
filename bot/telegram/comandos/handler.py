import re

from telebot.async_telebot import AsyncTeleBot
from telebot.types import Message

from bot.telegram.comandos.comando import COMANDOS_FUNCS


# Registra todos os handlers de mensagem
async def handler_comandos(mensagem: Message, bot: AsyncTeleBot) -> None:
    # Separa o comando em partes e remove itens em branco
    if not (partes := list(filter(lambda s: s, re.split("[_ ]", mensagem.text[1:])))):
        return

    # Obtém as partes do comando
    nome_comando = partes[0].split("@")[0]
    argumentos = partes[1:]
    # Se não é um comando válido
    if nome_comando not in COMANDOS_FUNCS:
        await bot.reply_to(
            mensagem,
            "❌ Comando inválido! Use /help para ver a lista de comandos.",
            parse_mode="HTML",
        )
        return
    # Executa o comando
    await COMANDOS_FUNCS[nome_comando].executar(mensagem, bot, argumentos)
