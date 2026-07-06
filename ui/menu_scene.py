"""Cena do menu principal, com submenu de opcoes (musica/sons)."""
import json

import pygame

from core import config
from core import fx as FX
from core.log import get_logger
from core.scene import Scene
from classes.Level import Level
from classes.Spritesheet import Spritesheet

log = get_logger(__name__)

MENU_ENTRIES = 4      # JOGAR / COMO JOGAR / OPCOES / SAIR
SETTINGS_ENTRIES = 3  # MUSICA / SONS / VOLTAR


class MenuScene(Scene):
    def __init__(self, screen: pygame.Surface, dashboard, sound) -> None:
        super().__init__()
        self.screen = screen
        self.dashboard = dashboard
        self.sound = sound
        self.state = 0
        self.inSettings = False
        self.music = True
        self.sfx = True
        self.level = Level(screen, sound, dashboard)
        self.level.loadLevel("Phase1")
        spritesheet = Spritesheet("./img/title_screen.png")
        self.menu_dot = spritesheet.image_at(
            0, 150, 2, colorkey=[255, 0, 220], ignoreTileSize=True
        )
        self.menu_dot2 = spritesheet.image_at(
            20, 150, 2, colorkey=[255, 0, 220], ignoreTileSize=True
        )
        self._loadSettings()

    # ---------- ciclo de vida ----------

    def on_enter(self) -> None:
        FX.reset()
        self.dashboard.state = "menu"
        self.dashboard.points = 0
        self.dashboard.time = 0
        self.dashboard.ticks = 0
        self.dashboard.yasmin = None
        if self.music and not self.sound.music_channel.get_busy():
            self.sound.music_channel.play(self.sound.soundtrack, loops=-1)

    # ---------- settings ----------

    def _loadSettings(self) -> None:
        try:
            with open(config.SETTINGS_PATH) as jsonData:
                data = json.load(jsonData)
            self.music = bool(data.get("sound", True))
            self.sfx = bool(data.get("sfx", True))
        except (IOError, OSError, ValueError) as exc:
            log.warning("settings.json ilegivel (%s); usando padroes", exc)
            self.music = True
            self.sfx = True
            self._saveSettings()
        self.sound.allowSFX = self.sfx

    def _saveSettings(self) -> None:
        data = {"sound": self.music, "sfx": self.sfx}
        with open(config.SETTINGS_PATH, "w") as outfile:
            json.dump(data, outfile)

    # ---------- eventos ----------

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE:
            if self.inSettings:
                self.inSettings = False
                self.state = 0
            else:
                self.manager.quit()
        elif event.key in (pygame.K_UP, pygame.K_k):
            if self.state > 0:
                self.state -= 1
        elif event.key in (pygame.K_DOWN, pygame.K_j):
            max_state = SETTINGS_ENTRIES - 1 if self.inSettings \
                else MENU_ENTRIES - 1
            if self.state < max_state:
                self.state += 1
        elif event.key == pygame.K_RETURN:
            if self.inSettings:
                self._selectSettings()
            else:
                self._selectMain()

    def _selectMain(self) -> None:
        if self.state == 0:  # JOGAR
            self.sound.music_channel.stop()
            from ui.gameplay_scene import GameplayScene
            self.manager.switch(GameplayScene(self.screen, self.dashboard,
                                              self.sound))
        elif self.state == 1:  # COMO JOGAR
            from ui.howtoplay_scene import HowToPlayScene
            self.manager.push(HowToPlayScene(self.screen))
        elif self.state == 2:  # OPCOES
            self.inSettings = True
            self.state = 0
        elif self.state == 3:  # SAIR
            self.manager.quit()

    def _selectSettings(self) -> None:
        if self.state == 0:  # MUSICA
            self.music = not self.music
            if self.music:
                self.sound.music_channel.play(self.sound.soundtrack, loops=-1)
            else:
                self.sound.music_channel.stop()
            self._saveSettings()
        elif self.state == 1:  # SONS
            self.sfx = not self.sfx
            self.sound.allowSFX = self.sfx
            self._saveSettings()
        elif self.state == 2:  # VOLTAR
            self.inSettings = False

    # ---------- frame ----------

    def run_frame(self, surface: pygame.Surface) -> None:
        self._drawBackground()
        self.dashboard.update()
        if self.inSettings:
            self._drawSettings()
        else:
            self._drawMenu()

    def _drawBackground(self) -> None:
        self.screen.blit(self.level.background, (0, 0))
        self.screen.blit(self.level.background, (self.level.bgWidth, 0))
        ground = self.level.sprites.spriteCollection.get("ground").image
        for y in range(13, 15):
            for x in range(0, 20):
                self.screen.blit(ground, (x * 32, y * 32))
        self.dashboard.drawText("CRAZY", 200, 100, 48)
        self.dashboard.drawText("WORLD", 200, 155, 48)
        sprites = self.level.sprites.spriteCollection
        self.screen.blit(sprites.get("yasmin_idle").image, (2 * 32, 12 * 32))
        self.screen.blit(sprites.get("bush_1").image, (14 * 32, 12 * 32))
        self.screen.blit(sprites.get("bush_2").image, (15 * 32, 12 * 32))
        self.screen.blit(sprites.get("bush_2").image, (16 * 32, 12 * 32))
        self.screen.blit(sprites.get("bush_2").image, (17 * 32, 12 * 32))
        self.screen.blit(sprites.get("bush_3").image, (18 * 32, 12 * 32))
        self.screen.blit(sprites.get("drone-1").image,
                         (int(18.5 * 32), 12 * 32))

    def _drawDots(self, count: int) -> None:
        for i in range(count):
            dot = self.menu_dot if self.state == i else self.menu_dot2
            self.screen.blit(dot, (145, 253 + i * 40))

    def _drawMenu(self) -> None:
        self._drawDots(MENU_ENTRIES)
        self.dashboard.drawText("JOGAR",      180, 260, 24)
        self.dashboard.drawText("COMO JOGAR", 180, 300, 24)
        self.dashboard.drawText("OPCOES",     180, 340, 24)
        self.dashboard.drawText("SAIR",       180, 380, 24)

    def _drawSettings(self) -> None:
        self._drawDots(SETTINGS_ENTRIES)
        self.dashboard.drawText("MUSICA", 180, 260, 24)
        self.dashboard.drawText("SIM" if self.music else "NAO", 340, 260, 24)
        self.dashboard.drawText("SONS", 180, 300, 24)
        self.dashboard.drawText("SIM" if self.sfx else "NAO", 340, 300, 24)
        self.dashboard.drawText("VOLTAR", 180, 340, 24)
