import sys
import pygame

from core import config
from core import fx as FX
from core import screen as Screen
from classes.Dashboard import Dashboard
from classes.Level import Level
from classes.Menu import Menu
from classes.Sound import Sound
from classes.VictoryScreen import VictoryScreen
from entities.Yasmin import Yasmin

PHASES = ["Phase1", "Phase2", "Phase3"]
PHASE_NAMES = ["1", "2", "3"]


def run_phase(screen, sound, dashboard, phase_name, phase_display, spawn_point=None):
    level = Level(screen, sound, dashboard)
    level.loadLevel(phase_name)

    dashboard.state = "start"
    dashboard.time = 0
    dashboard.ticks = 0
    dashboard.levelName = phase_display

    yasmin = Yasmin(0, 0, level, screen, dashboard, sound)
    dashboard.yasmin = yasmin

    if spawn_point is not None:
        yasmin.setPos(spawn_point[0] * 32, (spawn_point[1] - 1) * 32)
        yasmin.checkpoint = spawn_point
        for ent in level.entityList:
            if ent.type == "Checkpoint" and ent.tile_pos == spawn_point:
                ent.activated = True

    FX.reset()
    FX.phase_banner("FASE " + phase_display)
    FX.fade_in(30)

    clock = pygame.time.Clock()

    while True:
        pygame.display.set_caption(
            "Crazy World - Fase {} - {:d} FPS".format(phase_display, int(clock.get_fps()))
        )

        if FX.hitstop_active():
            FX.tick_hitstop()
            pygame.event.pump()
            Screen.present()
            clock.tick(config.FPS)
            continue

        if yasmin.pause:
            yasmin.pauseObj.update()
        else:
            level.drawLevel(yasmin.camera)
            yasmin.update()
            FX.update()
            FX.draw_world(screen, yasmin.camera)
            dashboard.update()

        Screen.present()
        clock.tick(config.FPS)

        if yasmin.restart_phase:
            return "restart", yasmin.checkpoint
        if yasmin.go_to_menu:
            return "menu", None
        if level.checkEndPortal(yasmin.rect):
            return "next", None


def make_menu_level(screen, sound, dashboard):
    level = Level(screen, sound, dashboard)
    level.loadLevel(PHASES[0])
    return level


def main():
    pygame.mixer.pre_init(44100, -16, 2, 4096)
    pygame.init()
    Screen.init()
    screen = Screen.get_surface()
    pygame.display.set_caption("Crazy World")

    sound = Sound()
    dashboard = Dashboard(screen=screen)

    menu_level = make_menu_level(screen, sound, dashboard)
    menu = Menu(screen, dashboard, menu_level, sound)
    dashboard.state = "menu"

    FX.reset()
    while not menu.start:
        menu.update()

    sound.music_channel.stop()

    victory_screen = VictoryScreen(screen, dashboard)

    current_phase = 0
    checkpoint = None

    while True:
        result, checkpoint_reached = run_phase(
            screen, sound, dashboard,
            PHASES[current_phase],
            PHASE_NAMES[current_phase],
            spawn_point=checkpoint,
        )

        if result == "next":
            checkpoint = None
            current_phase += 1
            if current_phase >= len(PHASES):
                victory_screen.show()
                current_phase = 0
                _back_to_menu(screen, sound, dashboard, menu)

        elif result == "restart":
            checkpoint = checkpoint_reached

        elif result == "menu":
            checkpoint = None
            current_phase = 0
            _back_to_menu(screen, sound, dashboard, menu)


def _back_to_menu(screen, sound, dashboard, menu):
    FX.reset()
    dashboard.state = "menu"
    dashboard.points = 0
    dashboard.time = 0
    dashboard.ticks = 0
    dashboard.yasmin = None
    menu.level = make_menu_level(screen, sound, dashboard)
    menu.start = False
    while not menu.start:
        menu.update()
    sound.music_channel.stop()


if __name__ == "__main__":
    main()
