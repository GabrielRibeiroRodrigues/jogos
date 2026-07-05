# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run the game
python main.py

# Run all tests
python -m pytest tests/ -v

# Run a single test file
python -m pytest tests/test_boss_brain.py -v

# Install dependencies
pip install -r requirements.txt
```

## Architecture

**Crazy World** is a 2D sci-fi platformer built with Pygame. The game has 3 phases (`Phase1`, `Phase2`, `Phase3`) loaded from JSON files in `levels/`. The main loop in `main.py` drives phase transitions, checkpoints, and menu navigation.

### Core systems

| Module | Role |
|--------|------|
| `classes/Level.py` | Loads level JSON, manages tile grid, entity list, enemy projectiles, and the end portal |
| `entities/Yasmin.py` | Player character — owns Camera, Collider, Input, and all traits |
| `classes/FX.py` | Module-level singleton: particles, screen shake, hit-stop, fade, phase banner. **Call `FX.reset()` between phases.** |
| `classes/Screen.py` | Pygame display surface wrapper (`Screen.init()`, `Screen.get_surface()`, `Screen.present()`) |
| `classes/Dashboard.py` | HUD: score, phase, timer, hearts, powerup bar, boss HP bar |
| `classes/CombatRules.py` | Pure combat logic (`is_stomp`, `apply_damage`) — testable without pygame display |

### Entity system

All entities extend `EntityBase` (`entities/EntityBase.py`), which provides:
- `vel` (Vec2D), `rect` (pygame.Rect), `gravity`, `hp`/`max_hp`
- `on_hit(direction, damage, knockback, pop)` — applies hit-stun and knockback
- `alive`: `True` = alive, `False` = dead-but-animating, `None` = remove from list

Entity types are identified by the string `self.type`:
- `"Mob"` — damageable by melee/stomp/projectiles
- `"Item"` — collectible (e.g. WeaponPowerup)
- `"Block"` — pushable/breakable tile-entities
- `"Checkpoint"` — respawn beacon

### Traits (player mechanics)

Traits in `traits/` are composable behaviors attached to Yasmin:
- `GoTrait` — horizontal movement, `heading` (1=right, -1=left)
- `JumpTrait` — jump + double-jump
- `DashTrait` — left-shift dash with iframe window
- `MeleeTrait` — 3-hit combo state machine; `combo_stage` 1–3; stage 3 is the finisher

`MeleeTrait` is **not** in `self.traits` dict (traits that run via `updateTraits()`); it is updated manually in `Yasmin.update()`.

### Boss system

`entities/BossBrain.py` is a pure state machine (no pygame dependency) for the Mega Bot:
- States: `idle → telegraph_charge → charge → stunned → idle → telegraph_jump → jump → idle`
- Enrages below 50% HP (faster charge, shorter idle, summons drones)
- `tick(player_dx, hit_wall, on_ground)` returns an event string on transitions

`entities/Boss.py` wraps `BossBrain` with rendering and integrates with the Level's entity/projectile lists.

### Level JSON format

```json
{
  "length": <int>,
  "level": {
    "layers": { "sky": {"x": [start, end], "y": [...]}, "ground": {"y": [...]} },
    "objects": { "bush": [[x,y],...], "cloud": [], "pipe": [[x,y,len],...], "sky": [], "ground": [] },
    "entities": {
      "Drone": [[x,y],...], "HeavyBot": [...], "Sentry": [...],
      "PowerBox": [...], "Checkpoint": [...], "MovingPlatform": [[x,y,w,h,dir],...],
      "Boss": [[x,y]], "EndPortal": [[x,y]]
    }
  }
}
```

The end portal spawns **disabled** when a Boss is present; it activates when the boss dies.

### Testing approach

Tests in `tests/` avoid pygame display by importing only pure logic classes:
- `test_boss_brain.py` — BossBrain state machine (no pygame)
- `test_combat_rules.py` — `is_stomp` / `apply_damage`
- `test_fx_logic.py` — FX particle/shake/hitstop logic
- `test_melee_combo.py` — MeleeTrait combo state machine
- `test_projectile.py` — Projectile movement/bounds

When adding new gameplay logic, extract pure rules into a separate module (like `CombatRules.py`) so they can be tested without a display.
