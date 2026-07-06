import pygame

from core import config
from core import fx as FX
from classes.Animation import Animation
from classes.Collider import Collider
from classes.EntityCollider import EntityCollider
from entities.EntityBase import EntityBase
from traits.leftrightwalk import LeftRightWalkTrait


class Drone(EntityBase):
    def __init__(self, screen, spriteColl, x, y, level, sound, dashboard):
        super().__init__(x, y - 1, config.ENEMY_GRAVITY)
        self.spriteCollection = spriteColl
        self.animation = Animation(
            [
                self.spriteCollection.get("drone-1").image,
                self.spriteCollection.get("drone-2").image,
            ]
        )
        self.screen = screen
        self.leftrightTrait = LeftRightWalkTrait(self, level)
        self.collision = Collider(self, level)
        self.type = "Mob"
        self.hp = 1
        self.max_hp = 1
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
                self.dashboard.points += 100
                FX.explosion(self.rect.centerx, self.rect.centery, (120, 220, 255))
                FX.float_text("100", self.rect.x + 3, self.rect.y)
                FX.shake(6, 3)
            self._draw(camera, flash=(self.hit_stun // 2) % 2 == 0)
            return

        self.leftrightTrait.update()
        self._draw(camera)
        self.animation.update()

    def _draw(self, camera, flash=False):
        image = self.animation.image
        if flash:
            image = image.convert_alpha()
            image.fill((180, 180, 180), special_flags=pygame.BLEND_RGB_ADD)
        self.screen.blit(image, (self.rect.x + camera.x, self.rect.y))

    def _onDead(self, camera):
        if self.timer < self.timeAfterDeath:
            self.screen.blit(
                self.spriteCollection.get("drone-flat").image,
                (self.rect.x + camera.x, self.rect.y),
            )
        else:
            self.alive = None
        self.timer += 0.1
