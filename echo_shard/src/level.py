"""Level loading and camera handling."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pygame

from ..settings import HEIGHT, TILE_SIZE, WIDTH
from .sprites import Platform
from .enemies import Slime


class Level:
    """Loads tile-based maps and manages world sprites."""

    def __init__(self, map_file: Path | str) -> None:
        self.tiles = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()

        self.world_width = 0
        self.world_height = 0
        self.player_spawn = pygame.math.Vector2(0, 0)
        self._offset = pygame.math.Vector2(0, 0)

        self.map_file = Path()
        self.load(map_file)

    def load(self, map_file: Path | str) -> None:
        map_path = Path(map_file)
        if not map_path.exists():
            raise FileNotFoundError(f"Level file not found: {map_path}")

        self.map_file = map_path
        self.tiles.empty()
        self.enemies.empty()
        self.all_sprites.empty()
        self.player_spawn.xy = (0, 0)
        self._offset.xy = (0, 0)

        rows = [line.rstrip("\n") for line in self.map_file.read_text().splitlines()]
        self._build_from_rows(rows)

    def _build_from_rows(self, rows: list[str]) -> None:
        self.world_height = len(rows) * TILE_SIZE
        max_columns = max((len(row) for row in rows), default=0)
        self.world_width = max_columns * TILE_SIZE

        for row_index, row in enumerate(rows):
            for col_index, tile in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                if tile == "X":
                    platform = Platform(x, y)
                    self.tiles.add(platform)
                    self.all_sprites.add(platform)
                elif tile == "P":
                    self.player_spawn.xy = (x, y)
                elif tile == "S":
                    slime = Slime(x, y + int(TILE_SIZE * 0.5))
                    self.enemies.add(slime)
                    self.all_sprites.add(slime)

    def update(self) -> None:
        self.enemies.update(self.tiles)

    def center_camera_on(self, target_rect: pygame.Rect) -> None:
        self._offset.x = target_rect.centerx - WIDTH // 2
        self._offset.y = target_rect.centery - HEIGHT // 2

        self._offset.x = max(0, min(self._offset.x, max(0, self.world_width - WIDTH)))
        self._offset.y = max(0, min(self._offset.y, max(0, self.world_height - HEIGHT)))

    def draw(self, surface: pygame.Surface, sprites: Iterable[pygame.sprite.Sprite]) -> None:
        for sprite in sprites:
            offset_rect = sprite.rect.move(-self._offset.x, -self._offset.y)
            surface.blit(sprite.image, offset_rect)

    @property
    def camera_offset(self) -> pygame.math.Vector2:
        return self._offset.copy()
