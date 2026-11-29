from telebot.async_telebot import AsyncTeleBot

from bot.telegram.botoes.msgbotao import MsgComBotoesDinamicos, MsgListaDeResultados, MsgMenu
from bot.telegram.botoes.resultados import Resultado
from bot.telegram.botoes.tipos import TipoResultado
from bot.textos.pessoas import TxtEmail, TxtPessoa, TxtSala, gerar_pgs_pessoa
from db.read.disciplina import buscar_horarios_por_nome_prof
from db.read.pesquisa import buscar_pesquisas_por_id_pessoa
from db.read.pessoa import buscar_pessoa_por_id, buscar_pessoas_por_nome
from entidades.pessoa import PessoaICMC


# Retorna uma string formatada com o resultado da busca do email
def msg_da_busca_do_email(nome: str) -> str:
    # Obtém resultados
    auto_sugerir, resultados = buscar_pessoas_por_nome(nome)
    if not resultados:
        txt = TxtPessoa.NAO_ENCONTRADA(nome)
    elif auto_sugerir:
        txt = TxtEmail.EMAIL(resultados[0].nome, resultados[0].email)
    else:
        lista = ((p.nome, p.email) for p in resultados)
        txt = TxtEmail.LISTAR(nome, len(resultados), lista)
    return txt

# Retorna uma string formatada com o resultado da busca da sala
def msg_da_busca_da_sala(nome: str) -> str:
    # Obtém resultados
    auto_sugerir, resultados = buscar_pessoas_por_nome(nome)
    if not resultados:
        txt = TxtPessoa.NAO_ENCONTRADA(nome)
    elif auto_sugerir:
        txt = TxtSala.SALA(resultados[0].nome, resultados[0].sala)
    else:
        lista = ((p.nome, p.sala) for p in resultados)
        txt = TxtSala.LISTAR(nome, len(resultados), lista)
    return txt

# Gera a mensagem correspondente ao menu de uma pessoa
def montar_menu_pessoa(bot: AsyncTeleBot, id_usuario: int, pessoa: PessoaICMC) -> MsgMenu:
    pesquisas = buscar_pesquisas_por_id_pessoa(pessoa.id_site)
    horarios = buscar_horarios_por_nome_prof(pessoa.nome)
    return MsgMenu(bot, id_usuario, gerar_pgs_pessoa(pessoa, pesquisas, horarios))


# Retorna uma string formatada com o resultado da busca da pessoa pelo ID
def msg_da_busca_da_pessoa_pelo_id(bot: AsyncTeleBot, id_usuario: int, id_pessoa: str) -> MsgMenu | str:
    pessoa = buscar_pessoa_por_id(id_pessoa)
    if not pessoa:
        return TxtPessoa.ID_NAO_ENCONTRADO(id_pessoa)
    return montar_menu_pessoa(bot, id_usuario, pessoa)

# Retorna a mensagem formatada com o resultado da busca da pessoa pelo nome
def msg_da_busca_da_pessoa_pelo_nome(bot: AsyncTeleBot, id_user: int, nome: str) -> MsgComBotoesDinamicos | str:
    # Obtém resultados
    auto_sugerir, resultados = buscar_pessoas_por_nome(nome)
    if not resultados:
        txt = TxtPessoa.NAO_ENCONTRADA(nome)
    elif auto_sugerir:
        txt = montar_menu_pessoa(bot, id_user, resultados[0])
    else:
        lista = [Resultado(p.nome, p.id_site) for p in resultados]
        txt = MsgListaDeResultados(bot, id_user, lista, nome, TipoResultado.PESSOA)
    return txt

