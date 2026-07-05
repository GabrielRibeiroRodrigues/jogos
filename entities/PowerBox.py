import pygame

from entities.EntityBase import EntityBase


class PowerBox(EntityBase):
    _FONT = None  # inicializado na primeira instancia (pygame ja esta ativo)

    def __init__(self, screen, x, y, sound, dashboard, level, gravity=0):
        super().__init__(x, y, gravity)
        self.screen = screen
        self.type = "Block"
        self.triggered = False
        self.spawned = False
        self.time = 0
        self.maxTime = 10
        self.sound = sound
        self.dashboard = dashboard
        self.level = level
        self.vel_anim = 1
        self._pulse = 0

        if PowerBox._FONT is None:
            PowerBox._FONT = pygame.font.SysFont("arial", 20, bold=True)

    def update(self, cam):
        if self.triggered:
            if not self.spawned:
                self.level.addWeaponPowerup(self.rect.x // 32, self.rect.y // 32 - 1)
                self.spawned = True
            if self.time < self.maxTime:
                self.time += 1
                self.rect.y -= self.vel_anim
            elif self.time < self.maxTime * 2:
                self.time += 1
                self.rect.y += self.vel_anim
        else:
            self._pulse = (self._pulse + 1) % 40

        self._draw(cam)

    def _draw(self, cam):
        dx = self.rect.x + cam.x
        dy = self.rect.y
        if not self.triggered:
            border = (0, 191, 255) if self._pulse < 20 else (0, 95, 143)
            pygame.draw.rect(self.screen, (10, 26, 46), (dx, dy, 32, 32))
            pygame.draw.rect(self.screen, border, (dx, dy, 32, 32), 2)
            txt = self._FONT.render("?", True, (255, 255, 255))
            self.screen.blit(txt, txt.get_rect(center=(dx + 16, dy + 16)))
        else:
            pygame.draw.rect(self.screen, (26, 26, 42), (dx, dy, 32, 32))
            pygame.draw.rect(self.screen, (51, 51, 51), (dx, dy, 32, 32), 2)
