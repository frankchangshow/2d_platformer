"""Enemy sprite classes."""
from __future__ import annotations

import pygame

from ..settings import ENEMY_COLOR, SLIME_IMAGE_PATH, TILE_SIZE


class Enemy(pygame.sprite.Sprite):
    """Base enemy class providing a rectangular body and velocity handling."""

    def __init__(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        image_path: str | None = None,
    ) -> None:
        super().__init__()
        self.image = self._load_image(width, height, image_path)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.velocity = pygame.math.Vector2(0, 0)

    def update(self, *_args, **_kwargs) -> None:  # pragma: no cover - meant to be overridden
        """Basic update hook; subclasses should implement actual behaviour."""

    @staticmethod
    def _load_image(width: int, height: int, image_path: str | None) -> pygame.Surface:
        if image_path:
            try:
                image = pygame.image.load(image_path).convert_alpha()
                return pygame.transform.smoothscale(image, (width, height))
            except (pygame.error, FileNotFoundError):
                pass
        image = pygame.Surface((width, height), pygame.SRCALPHA)
        image.fill(ENEMY_COLOR)
        return image


class Slime(Enemy):
    """Simple patrolling slime that reverses on hitting a wall."""

    def __init__(self, x: int, y: int, speed: float = 2.0) -> None:
        super().__init__(
            x,
            y,
            width=int(TILE_SIZE * 0.75),
            height=int(TILE_SIZE * 0.5),
            image_path=str(SLIME_IMAGE_PATH),
        )
        self.velocity.x = speed

    def update(self, tiles: pygame.sprite.Group) -> None:
        self.rect.x += int(self.velocity.x)
        collisions = pygame.sprite.spritecollide(self, tiles, False)
        for tile in collisions:
            if self.velocity.x > 0:
                self.rect.right = tile.rect.left
            elif self.velocity.x < 0:
                self.rect.left = tile.rect.right
            self.velocity.x *= -1
            break
