# Echo Shard – 2D Platformer Prototype

Echo Shard is a first-playable vertical slice for a Python/Pygame platformer inspired by atmospheric exploration games like *Hollow Knight* and the responsive controls of *Celeste*. This repository hosts the scaffold, core systems, placeholder art/audio, and iteration tools to continue building the game.

## Features

- **Playable Prototype:** `main.py` bootstraps a `Game` loop with camera follow, input handling, and level hot-swapping.
- **Robust Player Controller:** Coyote time, jump buffering, acceleration, friction, and a simple state machine.
- **Tilemap Loader:** Parses text maps (`levels/level_*.txt`), instantiates platforms/enemies, and centers the camera on the player.
- **Patrolling Slimes:** Basic enemy with collision-based direction reversal.
- **Placeholder Art & Audio:** Generated textures for player, tiles, and enemies plus synthesized music/SFX hooks.
- **Quick Iteration Tools:** Jump between levels with `[` and `]`, reload with `R`, and select specific maps with number keys.

## Getting Started

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install pygame
python -m echo_shard.main
```

## Controls

| Action | Input |
| --- | --- |
| Move | Arrow Keys / A & D |
| Jump | Space / W / Up Arrow |
| Reload Level | `R` |
| Previous/Next Level | `[` / `]` |
| Jump to Level n | `1` – `9` |
| Quit | `Esc` |

## Project Layout

```
echo_shard/
├── __init__.py
├── main.py
├── settings.py
├── assets/
│   ├── graphics/
│   │   ├── player/player.png
│   │   ├── enemies/slime.png
│   │   └── tileset/tile.png
│   ├── music/ambient_loop.wav
│   └── sfx/jump.wav
├── levels/
│   ├── level_1.txt
│   ├── level_2.txt
│   └── level_3.txt
└── src/
    ├── __init__.py
    ├── enemies.py
    ├── level.py
    ├── player.py
    └── sprites.py
```

## Next Steps

- Replace placeholder art/audio with production assets.
- Grow the enemy roster and add collectibles/power-ups.
- Build richer level layouts and environmental storytelling.
- Add automated headless tests (dummy video driver) for controller physics.

Happy hacking!
