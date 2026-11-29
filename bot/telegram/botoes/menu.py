from dataclasses import dataclass, field

from bot.telegram.botoes.tipos import ItemMenu


@dataclass
class Menu:
    lista_pgs: list[ItemMenu]  # Lista de botões do menu
    menu_atual: ItemMenu = field(init=False)

    def __post_init__(self) -> None:
        self.menu_atual = self.lista_pgs[0]

    # Retorna True se o menu foi efetivamente mudado
    def mudar_menu(self, menu: ItemMenu) -> bool:
        # Verifica a viabilidade de mudar
        if self.menu_atual == menu or menu not in self.lista_pgs:
            return False
        self.menu_atual = menu
        return True
