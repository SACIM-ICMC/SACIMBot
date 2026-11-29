from telebot.async_telebot import AsyncTeleBot

from bot.telegram.botoes.msgbotao import MsgComBotoesDinamicos, MsgListaDeResultados
from bot.telegram.botoes.resultados import Resultado
from bot.telegram.botoes.tipos import TipoResultado
from bot.textos.comissoes import TxtComissao
from db.read.comissao import buscar_comissao_por_cod_e_sigla, buscar_comissoes_por_nome


# Retorna uma string formatada com o resultado da busca da comissão pelo código e sigla
def msg_da_busca_da_comissao_pelo_cod_e_sigla(codigo: str, sigla: str) -> str:
    comissao = buscar_comissao_por_cod_e_sigla(codigo, sigla)
    if not comissao:
        return TxtComissao.COD_NAO_ENCONTRADO(codigo, sigla)
    return TxtComissao.COMISSAO(comissao)


# Retorna a mensagem formatada com o resultado da busca da comissão pelo nome
def msg_da_busca_da_comissao_pelo_nome(
    bot: AsyncTeleBot, id_user: int, nome: str
) -> MsgComBotoesDinamicos | str:
    # Obtém resultados
    auto_sugerir, resultados = buscar_comissoes_por_nome(nome)
    if not resultados:
        txt = TxtComissao.NAO_ENCONTRADA(nome)
    elif auto_sugerir:
        txt = TxtComissao.COMISSAO(resultados[0])
    else:
        lista = [Resultado(r.nome, f"{r.codigo}-{r.sigla}") for r in resultados]
        txt = MsgListaDeResultados(bot, id_user, lista, nome, TipoResultado.COMISSAO)
    return txt
