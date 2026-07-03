import pygame

INTERNAL_SIZE = (640, 480)
SCALE = 2

_renderer = None


class Renderer:
    def __init__(self):
        self.window = pygame.display.set_mode(
            (INTERNAL_SIZE[0] * SCALE, INTERNAL_SIZE[1] * SCALE)
        )
        self.surface = pygame.Surface(INTERNAL_SIZE).convert()

    def present(self):
        # Import local para evitar ciclo (FX ainda nao existe na Task 1;
        # o try/except mantem o Renderer funcional sem o FX)
        try:
            from classes import FX
            FX.draw_screen(self.surface)
            offset = FX.get_shake_offset()
        except ImportError:
            offset = (0, 0)
        scaled = pygame.transform.scale(self.surface, self.window.get_size())
        self.window.fill((0, 0, 0))
        self.window.blit(scaled, (offset[0] * SCALE, offset[1] * SCALE))
        pygame.display.flip()


def init():
    global _renderer
    _renderer = Renderer()
    return _renderer


def get_surface():
    return _renderer.surface


def present():
    _renderer.present()
