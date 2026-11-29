from telebot.async_telebot import AsyncTeleBot
from telebot.types import CallbackQuery
from telebot.types import EphemeralMessageParameters as Eph
from telebot.types import LinkPreviewOptions as LinkPrev

from bot.buscas.comissao import msg_da_busca_da_comissao_pelo_cod_e_sigla
from bot.buscas.disciplina import montar_msg_aulas_prof, msg_da_busca_da_disciplina_pelo_cod
from bot.buscas.pesquisa import msg_da_busca_da_pesquisa_pelo_id
from bot.buscas.pessoa import msg_da_busca_da_pessoa_pelo_id
from bot.telegram.botoes.callback import CallbackBotao, TipoCallbackBotao
from bot.telegram.botoes.msgbotao import MSGS_COM_BOTOES_DINAMICOS, MsgComBotoesDinamicos
from bot.telegram.botoes.tipos import CtrlResultado, ItemMenu, TipoResultado
from bot.textos.utils import MSG_EXPIRADA, MSG_USUARIO_INVALIDO


# Envia uma mensagem
async def enviar_msg_no_chat(
    bot: AsyncTeleBot, id_chat: int, saida: str | MsgComBotoesDinamicos
) -> None:
    if isinstance(saida, MsgComBotoesDinamicos):
        await saida.enviar_primeira_mensagem(id_chat)
    else:
        await bot.send_message(
            id_chat, saida, parse_mode="HTML", link_preview_options=LinkPrev(True)
        )


# Valida se um clique de botão é válido
async def validar_interacao(
    call: CallbackQuery, bot: AsyncTeleBot, id_msg: str
) -> MsgComBotoesDinamicos | None:
    # Obtém a mensagem
    msg = MSGS_COM_BOTOES_DINAMICOS.get(id_msg)

    if not msg:  # Se a mensagem não é válida mais
        txt = MSG_EXPIRADA
    elif call.from_user.id != msg.id_usuario:  # Se não foi o mesmo usuário que criou o menu
        txt = MSG_USUARIO_INVALIDO
    else:
        return msg

    await bot.send_message(
        call.message.chat.id,
        txt,
        ephemeral_message_parameters=Eph(call.from_user.id, call.id),
    )
    return None


async def handler_botoes(call: CallbackQuery, bot: AsyncTeleBot) -> None:
    # Se não for um callback botão válido
    if (cb := CallbackBotao.parse(call.data)) is None:
        return None

    await bot.answer_callback_query(call.id)  # Responde o callback
    if cb.tipo_cb_botao == TipoCallbackBotao.NOP:
        return
    if (msg := await validar_interacao(call, bot, cb.ident_msg)) is None:
        return

    # Executa a ação a depender do tipo do clique
    match cb.tipo_cb_botao:
        case TipoCallbackBotao.CTRL:
            await msg.executar_acao(CtrlResultado(cb.acao))

        case TipoCallbackBotao.MENU:
            await msg.executar_acao(ItemMenu(cb.acao))

        case TipoCallbackBotao.RES:
            id_chat = call.message.chat.id
            id_user = msg.id_usuario
            await msg.finalizar()
            # Envia a mensagem a depender do tipo do resultado
            match cb.acao:
                case TipoResultado.PESSOA.value:
                    txt = msg_da_busca_da_pessoa_pelo_id(bot, id_user, cb.arg)
                case TipoResultado.PESQUISA.value:
                    txt = msg_da_busca_da_pesquisa_pelo_id(bot, id_user, cb.arg)
                case TipoResultado.DISCIPLINA.value:
                    txt = msg_da_busca_da_disciplina_pelo_cod(bot, id_user, cb.arg)
                case TipoResultado.COMISSAO.value:
                    txt = msg_da_busca_da_comissao_pelo_cod_e_sigla(*cb.arg.split("-", 1))
                case TipoResultado.HORARIOS.value:
                    txt = montar_msg_aulas_prof(cb.arg)

            await enviar_msg_no_chat(bot, id_chat, txt)
