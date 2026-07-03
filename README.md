# Crazy World — Platformer in Python

A custom 2D sci-fi platformer built with Pygame: melee combo combat, hearts
and checkpoints, turret enemies and a final boss (Mega Bot).

## Running

* $ pip install -r requirements.txt
* $ python main.py

## Tests

* $ python -m pytest tests/ -v

## Controls

* Left/Right: move
* Space / Up: jump (press again mid-air for double jump)
* Left Shift: dash
* Left mouse click: melee attack (chain 3 clicks for a combo) / fire when
  the weapon powerup is active
* ESC / F5: pause

## Gameplay

* You have 3 hearts; touching enemies costs 1 (falling in a pit is instant death).
* Touch the beacon mid-level to set your respawn checkpoint.
* Stomp enemies from above, or use the 3-hit melee combo (3rd hit is stronger).
* Sentry turrets telegraph before shooting — destroy their shots with melee.
* Defeat the Mega Bot at the end of Phase 3 to open the victory portal.

## Dependencies
* pygame
* scipy
* pytest (tests only)
