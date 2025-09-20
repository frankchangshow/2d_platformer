"""Generic sprite classes for Echo Shard."""
import pygame

from ..settings import PLATFORM_COLOR, TILE_IMAGE_PATH, TILE_SIZE


class Platform(pygame.sprite.Sprite):
    """Solid tile platform the player can collide with."""

    _base_image: pygame.Surface | None = None

    def __init__(self, x: int, y: int, width: int = TILE_SIZE, height: int = TILE_SIZE) -> None:
        super().__init__()
        self.image = self._get_image(width, height)
        self.rect = self.image.get_rect(topleft=(x, y))

    @classmethod
    def _get_image(cls, width: int, height: int) -> pygame.Surface:
        if cls._base_image is None:
            cls._base_image = cls._load_base_image()
        if cls._base_image.get_size() == (width, height):
            return cls._base_image.copy()
        return pygame.transform.smoothscale(cls._base_image, (width, height))

    @staticmethod
    def _load_base_image() -> pygame.Surface:
        try:
            image = pygame.image.load(str(TILE_IMAGE_PATH)).convert_alpha()
        except (pygame.error, FileNotFoundError):
            image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            image.fill(PLATFORM_COLOR)
        return image
