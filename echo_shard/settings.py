"""Global settings and constants for Echo Shard."""

from pathlib import Path

WIDTH = 1280
HEIGHT = 720
FPS = 60

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PLAYER_COLOR = (50, 150, 255)
PLATFORM_COLOR = (120, 120, 120)
ENEMY_COLOR = (200, 50, 50)

GRAVITY = 0.8
FRICTION = -0.12
PLAYER_ACCEL = 0.7
PLAYER_JUMP_STRENGTH = -18

TILE_SIZE = 64
COYOTE_FRAMES = 6
JUMP_BUFFER_FRAMES = 6

BASE_DIR = Path(__file__).resolve().parent
ASSET_DIR = BASE_DIR / "assets"
PLAYER_IMAGE_PATH = ASSET_DIR / "graphics" / "player" / "player.png"
SLIME_IMAGE_PATH = ASSET_DIR / "graphics" / "enemies" / "slime.png"
TILE_IMAGE_PATH = ASSET_DIR / "graphics" / "tileset" / "tile.png"
BACKGROUND_MUSIC_PATH = ASSET_DIR / "music" / "ambient_loop.wav"
JUMP_SFX_PATH = ASSET_DIR / "sfx" / "jump.wav"
