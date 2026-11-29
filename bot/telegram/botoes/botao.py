from telebot.types import InlineKeyboardButton as Button
from telebot.types import InlineKeyboardMarkup as Markup

from bot.telegram.botoes.callback import CallbackData as CD
from bot.telegram.botoes.menu import Menu
from bot.telegram.botoes.resultados import ListaDeResultados
from bot.telegram.botoes.tipos import CtrlResultado, ItemMenu, TipoResultado

# Estilos de botão
PRIMARY = "primary"
DANGER = "danger"
SUCCESS = "success"

# Emojis
EMOJIS_CTRL = {
    CtrlResultado.PRIMEIRA: "⏪",
    CtrlResultado.ANTERIOR: "◀️",
    CtrlResultado.PROXIMA: "▶️",
    CtrlResultado.ULTIMA: "⏩",
}
EMOJIS_ITEM_MENU = {
    ItemMenu.CAPA_PESSOA: "🏠",
    ItemMenu.HORARIOS: "⏰",
    ItemMenu.CAPA_DISC: "🏠",
    ItemMenu.EMENTA: "📑",
    ItemMenu.AVALIACAO: "💯",
    ItemMenu.BIBLIOGRAFIA: "📚",
    ItemMenu.EXTENSAO: "🫂",
    ItemMenu.CAPA_PESQ: "🏠",
    ItemMenu.LINHAS: "📋",
    ItemMenu.REQUISITOS: "✅",
    ItemMenu.OFERECIMENTOS: "⏰",
}

# BOTÕES INATIVOS


# Botão de página
def gerar_botao_nro_pg(pg_atual: int, pg_total: int) -> Button:
    return Button(text=f"{pg_atual} / {pg_total}", callback_data=CD.nop())


# BOTÕES ATIVOS


# Para o botão de controle
def gerar_botao_ctrl_res(id_pg: str, tipo: CtrlResultado, habilitado: bool = True) -> Button:
    data = CD.ctrl_resultado(id_pg, tipo) if habilitado else CD.nop()
    style = SUCCESS if habilitado else None
    return Button(text=EMOJIS_CTRL[tipo], style=style, callback_data=data)


# Para o item da página do resultado
def gerar_botao_tipo_res(
    id_pg: str, id_entidade: str, num_item: int, tipo: TipoResultado
) -> Button:
    data = CD.tipo_resultado(id_pg, tipo, id_entidade)
    return Button(text=f"[{num_item}]", style=PRIMARY, callback_data=data)


# Para o item do menu
def gerar_botao_item_menu(id_menu: str, item_menu: ItemMenu, habilitado: bool = True) -> Button:
    data = CD.item_menu(id_menu, item_menu)
    style = SUCCESS if habilitado else None
    return Button(text=EMOJIS_ITEM_MENU[item_menu], style=style, callback_data=data)


# GERADORES DE LINHAS DE BOTÕES


def gerar_botoes_da_msg_lista(
    res: ListaDeResultados,
    ident_msg: str,
    tipo_res: TipoResultado,
) -> Markup:

    keyboard = Markup()
    # Adiciona se tem mais de uma pagina
    if res.nro_pgs != 1:
        ativ = res.pg_atual > 0
        b1 = gerar_botao_ctrl_res(ident_msg, CtrlResultado.PRIMEIRA, ativ)
        b2 = gerar_botao_ctrl_res(ident_msg, CtrlResultado.ANTERIOR, ativ)
        b3 = gerar_botao_nro_pg(res.pg_atual + 1, res.nro_pgs)  # Botão da paginação
        ativ = res.pg_atual < res.nro_pgs - 1
        b4 = gerar_botao_ctrl_res(ident_msg, CtrlResultado.PROXIMA, ativ)
        b5 = gerar_botao_ctrl_res(ident_msg, CtrlResultado.ULTIMA, ativ)
        # Adiciona todos
        keyboard.row(b1, b2, b3, b4, b5)

    # Adiciona os resultados nos menus
    botoes_itens = []
    for i in range(res.inicio, res.fim):
        botoes_itens.append(gerar_botao_tipo_res(ident_msg, res.lista[i].id_item, i + 1, tipo_res))
    keyboard.row(*botoes_itens)

    return keyboard


def gerar_botoes_da_msg_menu(menu: Menu, ident_msg: str) -> Markup:
    # Adiciona todos os botões na lista
    botoes = []
    for m in menu.lista_pgs:
        ativo = menu.menu_atual != m
        botoes.append(gerar_botao_item_menu(ident_msg, m, ativo))
    # Adiciona a lista no keyboard
    keyboard = Markup().row(*botoes)
    return keyboard
