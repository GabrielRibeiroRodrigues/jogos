import json
import sys
import pygame

from core import screen as Screen
from classes.HowToPlay import HowToPlay
from classes.Spritesheet import Spritesheet


class Menu:
    def __init__(self, screen, dashboard, level, sound):
        self.screen = screen
        self.sound = sound
        self.start = False
        self.inSettings = False
        self.state = 0
        self.level = level
        self.music = True
        self.sfx = True
        self.dashboard = dashboard
        self.howToPlay = HowToPlay(screen, dashboard)
        self.spritesheet = Spritesheet("./img/title_screen.png")
        self.menu_banner = self.spritesheet.image_at(
            0, 60, 2, colorkey=[255, 0, 220], ignoreTileSize=True,
            xTileSize=180, yTileSize=88,
        )
        self.menu_dot = self.spritesheet.image_at(
            0, 150, 2, colorkey=[255, 0, 220], ignoreTileSize=True
        )
        self.menu_dot2 = self.spritesheet.image_at(
            20, 150, 2, colorkey=[255, 0, 220], ignoreTileSize=True
        )
        self.loadSettings("./settings.json")

    def update(self):
        self.checkInput()
        self.drawMenuBackground()
        self.dashboard.update()
        if not self.inSettings:
            self.drawMenu()
        else:
            self.drawSettings()

    def drawDot(self):
        positions = [253, 293, 333, 373]
        for i, y in enumerate(positions):
            dot = self.menu_dot if self.state == i else self.menu_dot2
            self.screen.blit(dot, (145, y))

    def loadSettings(self, url):
        try:
            with open(url) as jsonData:
                data = json.load(jsonData)
                if data["sound"]:
                    self.music = True
                    self.sound.music_channel.play(self.sound.soundtrack, loops=-1)
                else:
                    self.music = False
                if data["sfx"]:
                    self.sfx = True
                    self.sound.allowSFX = True
                else:
                    self.sound.allowSFX = False
                    self.sfx = False
        except (IOError, OSError):
            self.music = False
            self.sound.allowSFX = False
            self.sfx = False
            self.saveSettings("./settings.json")

    def saveSettings(self, url):
        data = {"sound": self.music, "sfx": self.sfx}
        with open(url, "w") as outfile:
            json.dump(data, outfile)

    def drawMenu(self):
        self.drawDot()
        self.dashboard.drawText("JOGAR",      180, 260, 24)
        self.dashboard.drawText("COMO JOGAR", 180, 300, 24)
        self.dashboard.drawText("OPCOES",     180, 340, 24)
        self.dashboard.drawText("SAIR",       180, 380, 24)

    def drawMenuBackground(self, withBanner=True):
        self.screen.blit(self.level.background, (0, 0))
        self.screen.blit(self.level.background, (self.level.bgWidth, 0))
        for y in range(13, 15):
            for x in range(0, 20):
                self.screen.blit(
                    self.level.sprites.spriteCollection.get("ground").image,
                    (x * 32, y * 32),
                )
        if withBanner:
            self.dashboard.drawText("CRAZY", 200, 100, 48)
            self.dashboard.drawText("WORLD", 200, 155, 48)
        self.screen.blit(
            self.level.sprites.spriteCollection.get("yasmin_idle").image,
            (2 * 32, 12 * 32),
        )
        self.screen.blit(
            self.level.sprites.spriteCollection.get("bush_1").image, (14 * 32, 12 * 32)
        )
        self.screen.blit(
            self.level.sprites.spriteCollection.get("bush_2").image, (15 * 32, 12 * 32)
        )
        self.screen.blit(
            self.level.sprites.spriteCollection.get("bush_2").image, (16 * 32, 12 * 32)
        )
        self.screen.blit(
            self.level.sprites.spriteCollection.get("bush_2").image, (17 * 32, 12 * 32)
        )
        self.screen.blit(
            self.level.sprites.spriteCollection.get("bush_3").image, (18 * 32, 12 * 32)
        )
        self.screen.blit(
            self.level.sprites.spriteCollection.get("drone-1").image, (int(18.5 * 32), 12 * 32)
        )

    def drawSettings(self):
        settings_positions = [253, 293, 333]
        for i, y in enumerate(settings_positions):
            dot = self.menu_dot if self.state == i else self.menu_dot2
            self.screen.blit(dot, (145, y))
        self.dashboard.drawText("MUSICA", 180, 260, 24)
        self.dashboard.drawText("SIM" if self.music else "NAO", 340, 260, 24)
        self.dashboard.drawText("SONS", 180, 300, 24)
        self.dashboard.drawText("SIM" if self.sfx else "NAO", 340, 300, 24)
        self.dashboard.drawText("VOLTAR", 180, 340, 24)

    def checkInput(self):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.inSettings:
                        self.inSettings = False
                        self.state = 0
                    else:
                        pygame.quit()
                        sys.exit()
                elif event.key == pygame.K_UP or event.key == pygame.K_k:
                    if self.state > 0:
                        self.state -= 1
                elif event.key == pygame.K_DOWN or event.key == pygame.K_j:
                    max_state = 2 if self.inSettings else 3
                    if self.state < max_state:
                        self.state += 1
                elif event.key == pygame.K_RETURN:
                    if not self.inSettings:
                        if self.state == 0:
                            self.start = True
                        elif self.state == 1:
                            self.howToPlay.show()
                        elif self.state == 2:
                            self.inSettings = True
                            self.state = 0
                        elif self.state == 3:
                            pygame.quit()
                            sys.exit()
                    else:
                        if self.state == 0:
                            if self.music:
                                self.sound.music_channel.stop()
                                self.music = False
                            else:
                                self.sound.music_channel.play(self.sound.soundtrack, loops=-1)
                                self.music = True
                            self.saveSettings("./settings.json")
                        elif self.state == 1:
                            if self.sfx:
                                self.sound.allowSFX = False
                                self.sfx = False
                            else:
                                self.sound.allowSFX = True
                                self.sfx = True
                            self.saveSettings("./settings.json")
                        elif self.state == 2:
                            self.inSettings = False
        Screen.present()
