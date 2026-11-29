from telebot.async_telebot import AsyncTeleBot

from bot.telegram.botoes.msgbotao import MsgComBotoesDinamicos, MsgListaDeResultados, MsgMenu
from bot.telegram.botoes.resultados import Resultado
from bot.telegram.botoes.tipos import TipoResultado
from bot.textos.pesquisas import TxtPesquisa, gerar_pgs_pesquisa
from db.read.pesquisa import buscar_pesquisa_por_id, buscar_pesquisas_por_nome


# Retorna uma string formatada com o resultado da busca da pesquisa pelo ID
def msg_da_busca_da_pesquisa_pelo_id(bot: AsyncTeleBot, id_usuario: int, id_pesquisa: str) -> MsgMenu | str:
    pesquisa = buscar_pesquisa_por_id(id_pesquisa)
    if not pesquisa:
        return TxtPesquisa.ID_NAO_ENCONTRADO(id_pesquisa)
    return MsgMenu(bot, id_usuario, gerar_pgs_pesquisa(pesquisa))


# Retorna a mensagem formatada com o resultado da busca da pesquisa pelo nome
def msg_da_busca_da_pesquisa_pelo_nome(
    bot: AsyncTeleBot, id_user: int, nome: str
) -> MsgComBotoesDinamicos | str:
    # Obtém resultados
    auto_sugerir, resultados = buscar_pesquisas_por_nome(nome)
    if not resultados:
        txt = TxtPesquisa.NAO_ENCONTRADA(nome)
    elif auto_sugerir:
        txt = MsgMenu(bot, id_user, gerar_pgs_pesquisa(resultados[0]))
    else:
        lista = [Resultado(p.nome, p.id_site) for p in resultados]
        txt = MsgListaDeResultados(bot, id_user, lista, nome, TipoResultado.PESQUISA)
    return txt
