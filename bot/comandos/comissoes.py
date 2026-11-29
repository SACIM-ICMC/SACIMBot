from telebot.async_telebot import AsyncTeleBot
from telebot.types import Message

from bot.buscas.comissao import msg_da_busca_da_comissao_pelo_nome
from bot.telegram.comandos.comando import criar_comando
from bot.textos.comissoes import TxtComissao
from bot.utils import check_args, enviar_msg
from constantes import CodigosCoCs, CodigosDeptos, SiglasComissoes
from db.read.comissao import (
    obter_presidencia_por_cod_e_sigla,
    obter_representantes_discentes,
)


@criar_comando(
    nome="comissao",
    descricao="Mandatos de uma comissão",
    validador=check_args,
    msg_erro="❌ Uso correto do comando: comissao [nome]",
)
async def comissao(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:

    nome = " ".join(args)  # Nome da comissão a ser buscada
    txt = msg_da_busca_da_comissao_pelo_nome(bot, msg.from_user.id, nome)
    await enviar_msg(bot, msg, txt)


@criar_comando(nome="coc", descricao="Coordenações de Curso")
async def coc(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
    # Obtém as coordenações e os RDs
    cocs = {}
    rds = {}
    for item in CodigosCoCs:
        cocs[item.name] = obter_presidencia_por_cod_e_sigla(item.value, SiglasComissoes.COC)
        rds[item.name] = obter_representantes_discentes(item.value, SiglasComissoes.COC)
    # Monta o texto
    txt = TxtComissao.COC(cocs, rds)
    # Responde o bot
    await bot.reply_to(msg, txt, parse_mode="HTML")


@criar_comando(nome="depto", descricao="Departamentos")
async def depto(msg: Message, bot: AsyncTeleBot, args: list[str]) -> None:
    # Obtém as chefias
    deptos = {}
    rds = {}
    for item in CodigosDeptos:
        deptos[item.name] = obter_presidencia_por_cod_e_sigla(item.value, SiglasComissoes.DEPTO)
        rds[item.name] = obter_representantes_discentes(item.value, SiglasComissoes.DEPTO)
    # Monta o texto
    txt = TxtComissao.DEPTO(deptos, rds)
    # Responde o bot
    await bot.reply_to(msg, txt, parse_mode="HTML")
