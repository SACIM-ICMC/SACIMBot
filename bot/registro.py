import asyncio
from datetime import datetime, timedelta
from importlib import import_module
from pathlib import Path

from telebot.async_telebot import AsyncTeleBot

from bot.telegram.botoes.callback import CallbackBotao
from bot.telegram.botoes.handler import handler_botoes
from bot.telegram.botoes.msgbotao import MSGS_COM_BOTOES_DINAMICOS
from bot.telegram.comandos.comando import COMANDOS_BOT
from bot.telegram.comandos.handler import handler_comandos
from constantes import Caminhos


# Registra os comandos do bot no Telegram
async def registrar_comandos(bot: AsyncTeleBot) -> None:

    # Só de importar os arquivos, os comandos já são registrados
    for arq in Path(Caminhos.PASTA_COMANDOS).glob("*.py"):
        import_module(Caminhos.CMD(arq.stem))

    # Registra todos os comandos no menu do bot, priorizando os mais úteis
    with open(Caminhos.COMANDOS_UTEIS, encoding="utf-8") as txt:
        comandos_uteis = txt.read().split("\n")
        for c in COMANDOS_BOT:
            if c.command in comandos_uteis:
                c.description = "⭐ " + c.description

        await bot.delete_my_commands()  # Deleta os antigos
        COMANDOS_BOT.sort(key=lambda c: c.command.lower())  # Põe em ordem alfabética
        await bot.set_my_commands(COMANDOS_BOT)  # Define os novos

    # Handler de comandos
    bot.register_message_handler(
        handler_comandos, func=lambda m: m.text and m.text.startswith("/"), pass_bot=True
    )


# Registra os handlers de apertos de botões e outras interações
async def registrar_query_handlers(bot: AsyncTeleBot) -> None:

    # Handler de botões
    bot.register_callback_query_handler(
        handler_botoes, func=lambda c: CallbackBotao.eh_cb_botao(c.data), pass_bot=True
    )


# Remove mensagens com botões dinâmicos após certo tempo
async def remover_mensagens_expiradas() -> None:
    while True:
        limite = datetime.now() - timedelta(days=5)  # 5 dias

        expiradas = [
            chave for chave, msg in MSGS_COM_BOTOES_DINAMICOS.items() if msg.data_criacao <= limite
        ]
        for chave in expiradas:
            del MSGS_COM_BOTOES_DINAMICOS[chave]
        await asyncio.sleep(60 * 60)  # Verifica a cada hora
