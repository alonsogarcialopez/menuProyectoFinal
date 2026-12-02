import pygame as pg
import sys_config
import resources.colors as colors


# Colores de respaldo por si no estan definidos en resources/colors.py
BG_COLOR = getattr(colors, "BLACK", (18, 20, 28))
TEXT_COLOR = getattr(colors, "WHITE", (245, 245, 245))
BTN_NORMAL = (42, 46, 62)
BTN_HOVER = (72, 80, 108)
BTN_BORDER = (160, 170, 195)
SUBTITLE_COLOR = (180, 188, 205)


class Menu:
    def __init__(self, screen, fullscreen=True):
        self.screen = screen
        self.fullscreen = fullscreen
        self._clicked = False

        self.font_title = pg.font.SysFont("arial", 58, bold=True)
        self.font_sub = pg.font.SysFont("arial", 18)
        self.font_btn = pg.font.SysFont("arial", 28, bold=True)

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            self._clicked = True

    def _draw_button(self, text, cx, cy, w=280, h=54):
        rect = pg.Rect(0, 0, w, h)
        rect.center = (cx, cy)

        mouse_pos = pg.mouse.get_pos()
        hover = rect.collidepoint(mouse_pos)

        pg.draw.rect(
            self.screen,
            BTN_HOVER if hover else BTN_NORMAL,
            rect,
            border_radius=8,
        )
        pg.draw.rect(
            self.screen,
            TEXT_COLOR if hover else BTN_BORDER,
            rect,
            width=2,
            border_radius=8,
        )

        label = self.font_btn.render(text, True, TEXT_COLOR)
        self.screen.blit(label, label.get_rect(center=rect.center))

        return hover and self._clicked

    def toggle_fullscreen(self):
        self.fullscreen = not self.fullscreen
        if self.fullscreen:
            self.screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
        else:
            self.screen = pg.display.set_mode((sys_config.MSW, sys_config.MSH))
        return self.screen

    def draw(self):
        w, h = self.screen.get_size()
        self.screen.fill(BG_COLOR)

        # Titulo y controles basicos
        title = self.font_title.render("HAPPY JUMPER", True, TEXT_COLOR)
        controls = self.font_sub.render(
            "A / D o Flechas: Mover   |   Espacio: Saltar   |   ESC / P: Pausa",
            True,
            SUBTITLE_COLOR,
        )

        self.screen.blit(title, title.get_rect(center=(w // 2, h // 2 - 140)))
        self.screen.blit(controls, controls.get_rect(center=(w // 2, h // 2 - 82)))

        # Botones
        play_btn = self._draw_button("JUGAR", w // 2, h // 2 - 10)
        mode_label = "PANTALLA: COMPLETA" if self.fullscreen else "PANTALLA: VENTANA"
        mode_btn = self._draw_button(mode_label, w // 2, h // 2 + 60, w=340)
        exit_btn = self._draw_button("SALIR", w // 2, h // 2 + 130)

        self._clicked = False

        if mode_btn:
            self.screen = self.toggle_fullscreen()
            return "mode_changed"
        if play_btn:
            return "play"
        if exit_btn:
            return "exit"

        return None


# Prueba rapida ejecutando menu.py solo
if __name__ == "__main__":
    pg.init()
    pantalla = pg.display.set_mode((0, 0), pg.FULLSCREEN)
    pg.display.set_caption("Menu - Prueba")
    reloj = pg.time.Clock()

    menu = Menu(pantalla, fullscreen=True)
    running = True

    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            menu.handle_event(event)

        pantalla = menu.screen
        accion = menu.draw()

        if accion == "exit":
            running = False
        elif accion == "play":
            print("Iniciar partida")
            running = False

        pg.display.flip()
        reloj.tick(sys_config.FPS)

    pg.quit()