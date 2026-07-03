import sys
import pygame

from classes import Screen


class HowToPlay:
    def __init__(self, screen, dashboard):
        self.screen = screen
        self.dashboard = dashboard

    def show(self):
        clock = pygame.time.Clock()
        font_title = pygame.font.SysFont("monospace", 30, bold=True)
        font_sec = pygame.font.SysFont("monospace", 18, bold=True)
        font_body = pygame.font.SysFont("monospace", 16)

        controls = [
            ("MOVER",        "SETA ESQUERDA / DIREITA"),
            ("PULAR",        "ESPACO ou SETA CIMA"),
            ("CORRER",       "SHIFT ESQUERDO"),
            ("ATACAR",       "CLIQUE ESQUERDO do mouse"),
            ("PAUSAR",       "ESC ou F5"),
        ]
        tips = [
            "Colete gemas para ganhar pontos.",
            "Pise nos inimigos para eliminá-los.",
            "Chegue ao portal verde para avançar.",
            "Plataformas moveis ajudam a cruzar abismos.",
        ]

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
                        return

            w, h = self.screen.get_size()
            self.screen.fill((5, 10, 30))

            # Title
            title = font_title.render("COMO JOGAR", True, (0, 220, 180))
            self.screen.blit(title, (w // 2 - title.get_width() // 2, 30))

            pygame.draw.line(self.screen, (0, 180, 140), (60, 75), (w - 60, 75), 2)

            # Controls section
            sec = font_sec.render("CONTROLES", True, (255, 220, 80))
            self.screen.blit(sec, (70, 95))

            for i, (action, key) in enumerate(controls):
                y = 125 + i * 30
                action_surf = font_body.render(action, True, (200, 200, 255))
                key_surf = font_body.render(key, True, (200, 200, 200))
                self.screen.blit(action_surf, (90, y))
                self.screen.blit(key_surf, (280, y))

            pygame.draw.line(self.screen, (60, 60, 100),
                             (60, 125 + len(controls) * 30 + 5),
                             (w - 60, 125 + len(controls) * 30 + 5), 1)

            # Tips section
            tip_y = 125 + len(controls) * 30 + 20
            sec2 = font_sec.render("DICAS", True, (255, 220, 80))
            self.screen.blit(sec2, (70, tip_y))
            for i, tip in enumerate(tips):
                surf = font_body.render("* " + tip, True, (180, 180, 180))
                self.screen.blit(surf, (90, tip_y + 30 + i * 28))

            # Footer
            hint = font_body.render("Pressione ENTER ou ESC para voltar", True, (100, 100, 120))
            self.screen.blit(hint, (w // 2 - hint.get_width() // 2, h - 35))

            Screen.present()
            clock.tick(60)
