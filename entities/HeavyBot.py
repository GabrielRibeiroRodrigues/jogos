import pygame

from core import config
from core import fx as FX
from classes.Animation import Animation
from classes.Collider import Collider
from classes.EntityCollider import EntityCollider
from entities.EntityBase import EntityBase
from traits.leftrightwalk import LeftRightWalkTrait


class HeavyBot(EntityBase):
    def __init__(self, screen, spriteColl, x, y, level, sound, dashboard):
        super().__init__(x, y - 1, config.ENEMY_GRAVITY)
        self.spriteCollection = spriteColl
        self.animation = Animation(
            [
                self.spriteCollection.get("heavybot-1").image,
                self.spriteCollection.get("heavybot-2").image,
            ]
        )
        self.screen = screen
        self.leftrightTrait = LeftRightWalkTrait(self, level)
        self.collision = Collider(self, level)
        self.type = "Mob"
        self.hp = 2
        self.max_hp = 2
        self.dashboard = dashboard
        self.levelObj = level
        self.sound = sound

    def update(self, camera):
        if self.alive is None:
            return

        if not self.alive:
            self._onDead(camera)
            return

        self.applyGravity()

        if self.hit_stun > 0:
            self.hit_stun -= 1
            self.rect.y += int(self.vel.y)
            self.collision.checkY()
            self.rect.x += int(self.knockback_vel)
            self.knockback_vel *= 0.8
            if self.hit_stun == 0 and self.hp <= 0:
                self.alive = False
                self.timer = 0
                self.dashboard.points += 200
                FX.explosion(self.rect.centerx, self.rect.centery - 16, (255, 160, 60))
                FX.float_text("200", self.rect.x + 3, self.rect.y - 32)
                FX.shake(6, 3)
            self._draw(camera, flash=(self.hit_stun // 2) % 2 == 0)
            return

        self.leftrightTrait.update()
        self._draw(camera)
        self.animation.update()

    def _draw(self, camera, flash=False):
        key = "heavybot-1" if self.hp >= 2 else "heavybot-damaged"
        frame = self.spriteCollection.get(key).image
        if self.leftrightTrait.direction == 1:
            frame = pygame.transform.flip(frame, True, False)
        if flash:
            frame = frame.convert_alpha()
            frame.fill((180, 180, 180), special_flags=pygame.BLEND_RGB_ADD)
        self.screen.blit(frame, (self.rect.x + camera.x, self.rect.y - 32))

    def _onDead(self, camera):
        if self.timer < self.timeAfterDeath:
            frame = self.spriteCollection.get("heavybot-damaged").image
            self.screen.blit(frame, (self.rect.x + camera.x, self.rect.y - 32))
        else:
            self.alive = None
        self.timer += 0.1
