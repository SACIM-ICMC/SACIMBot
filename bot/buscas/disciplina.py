from telebot.async_telebot import AsyncTeleBot

from bot.telegram.botoes.msgbotao import MsgComBotoesDinamicos, MsgListaDeResultados, MsgMenu
from bot.telegram.botoes.resultados import Resultado
from bot.telegram.botoes.tipos import TipoResultado
from bot.textos.disciplinas import TxtDisc, TxtHorarios, gerar_pgs_disciplina
from db.read.disciplina import (
    buscar_disc_por_codigo,
    buscar_discs_por_nome,
    buscar_docentes_por_nome,
    buscar_horarios_por_nome_prof,
    buscar_oferecimentos_por_codigo_disc,
    buscar_requisitos_por_codigo_disc,
)
from entidades.disciplina import Disciplina


# Gera a mensagem correspondente ao menu de uma disciplina
def montar_menu_disciplina(bot: AsyncTeleBot, id_usuario: int, disciplina: Disciplina) -> MsgMenu:
    requisitos = buscar_requisitos_por_codigo_disc(disciplina.codigo)
    oferecimentos = buscar_oferecimentos_por_codigo_disc(disciplina.codigo)
    return MsgMenu(bot, id_usuario, gerar_pgs_disciplina(disciplina, requisitos, oferecimentos))


# Retorna uma string formatada com o resultado da busca da disciplina pelo codigo
def msg_da_busca_da_disciplina_pelo_cod(
    bot: AsyncTeleBot, id_usuario: int, codigo: str
) -> MsgMenu | str:
    disc = buscar_disc_por_codigo(codigo)
    if not disc:
        return TxtDisc.COD_NAO_ENCONTRADO(codigo)
    return montar_menu_disciplina(bot, id_usuario, disc)


# Retorna a mensagem formatada com o resultado da busca da disciplina pelo nome
def msg_da_busca_da_disciplina_pelo_nome(
    bot: AsyncTeleBot, id_user: int, nome: str
) -> MsgComBotoesDinamicos | str:
    # Obtém resultados
    auto_sugerir, resultados = buscar_discs_por_nome(nome)
    if not resultados:
        txt = TxtDisc.NOME_NAO_ENCONTRADO(nome)
    elif auto_sugerir:
        txt = montar_menu_disciplina(bot, id_user, resultados[0])
    else:
        lista = [Resultado(f"({r.codigo}) {r.nome}", r.codigo) for r in resultados]
        txt = MsgListaDeResultados(bot, id_user, lista, nome, TipoResultado.DISCIPLINA)
    return txt


# Gera a mensagem correspondente às aulas de um docente
def montar_msg_aulas_prof(nome: str) -> str:
    return TxtHorarios.HORARIOS(nome, buscar_horarios_por_nome_prof(nome))


# Retorna a mensagem formatada com o resultado da busca de aulas pelo nome do docnete
def msg_da_busca_das_aulas_pelo_nome(
    bot: AsyncTeleBot, id_user: int, nome: str
) -> MsgComBotoesDinamicos | str:
    # Obtém resultados
    resultados = buscar_docentes_por_nome(nome)
    if not resultados:
        txt = TxtHorarios.DOCENTE_NAO_ENCONTRADO(nome)
    elif len(resultados) == 1:
        txt = montar_msg_aulas_prof(resultados[0])
    else:
        lista = [Resultado(r, r) for r in resultados]
        txt = MsgListaDeResultados(bot, id_user, lista, nome, TipoResultado.HORARIOS)
    return txt
