"""Player sprite and movement logic."""
from __future__ import annotations

import pygame

from ..settings import (
    COYOTE_FRAMES,
    FRICTION,
    GRAVITY,
    JUMP_BUFFER_FRAMES,
    PLAYER_ACCEL,
    PLAYER_COLOR,
    PLAYER_IMAGE_PATH,
    PLAYER_JUMP_STRENGTH,
)


class Player(pygame.sprite.Sprite):
    WIDTH = 32
    HEIGHT = 64
    _base_image: pygame.Surface | None = None

    def __init__(self, position: tuple[int, int], jump_sound: pygame.mixer.Sound | None = None) -> None:
        super().__init__()
        self.image = self._get_image()
        self.rect = self.image.get_rect(topleft=position)

        self.pos = pygame.math.Vector2(self.rect.x, self.rect.y)
        self.vel = pygame.math.Vector2(0, 0)
        self.acc = pygame.math.Vector2(0, 0)

        self.is_grounded = False
        self.state = "idle"
        self._coyote_timer = 0
        self._jump_buffer_timer = 0
        self._jump_sound = jump_sound

    def update(self, keys: pygame.key.ScancodeWrapper, tiles: pygame.sprite.Group) -> None:
        self._apply_horizontal_movement(keys)
        self._resolve_horizontal_collisions(tiles)

        self._apply_vertical_movement()
        self._resolve_vertical_collisions(tiles)

        self._update_timers()
        self._attempt_buffered_jump()
        self._update_state()

    def trigger_jump_buffer(self) -> None:
        self._jump_buffer_timer = JUMP_BUFFER_FRAMES

    def _apply_horizontal_movement(self, keys: pygame.key.ScancodeWrapper) -> None:
        self.acc.x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.acc.x -= PLAYER_ACCEL
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.acc.x += PLAYER_ACCEL

        self.acc.x += self.vel.x * FRICTION
        self.vel.x += self.acc.x
        self.pos.x += self.vel.x + 0.5 * self.acc.x
        self.rect.x = int(self.pos.x)

    def _apply_vertical_movement(self) -> None:
        self.acc.y = GRAVITY
        self.vel.y += self.acc.y
        self.pos.y += self.vel.y + 0.5 * self.acc.y
        self.rect.y = int(self.pos.y)

    def _resolve_horizontal_collisions(self, tiles: pygame.sprite.Group) -> None:
        collisions = pygame.sprite.spritecollide(self, tiles, False)
        for tile in collisions:
            if self.vel.x > 0:
                self.rect.right = tile.rect.left
            elif self.vel.x < 0:
                self.rect.left = tile.rect.right
            self.pos.x = self.rect.x
            self.vel.x = 0

    def _resolve_vertical_collisions(self, tiles: pygame.sprite.Group) -> None:
        collisions = pygame.sprite.spritecollide(self, tiles, False)
        self.is_grounded = False
        for tile in collisions:
            if self.vel.y > 0:
                self.rect.bottom = tile.rect.top
                self.vel.y = 0
                self.is_grounded = True
            elif self.vel.y < 0:
                self.rect.top = tile.rect.bottom
                self.vel.y = 0
            self.pos.y = self.rect.y

    def _update_timers(self) -> None:
        if self.is_grounded:
            self._coyote_timer = COYOTE_FRAMES
        elif self._coyote_timer > 0:
            self._coyote_timer -= 1

        if self._jump_buffer_timer > 0:
            self._jump_buffer_timer -= 1

    def _attempt_buffered_jump(self) -> None:
        if self._jump_buffer_timer > 0 and (self.is_grounded or self._coyote_timer > 0):
            self._jump()
            self._jump_buffer_timer = 0

    def _jump(self) -> None:
        self.vel.y = PLAYER_JUMP_STRENGTH
        self.is_grounded = False
        self._coyote_timer = 0
        if self._jump_sound:
            self._jump_sound.play()

    def _update_state(self) -> None:
        if self.vel.y < -1:
            self.state = "jumping"
        elif self.vel.y > 1 and not self.is_grounded:
            self.state = "falling"
        elif abs(self.vel.x) > 0.5:
            self.state = "running"
        else:
            self.state = "idle"

    @classmethod
    def _get_image(cls) -> pygame.Surface:
        if cls._base_image is None:
            cls._base_image = cls._load_base_image()
        return cls._base_image.copy()

    @staticmethod
    def _load_base_image() -> pygame.Surface:
        try:
            image = pygame.image.load(str(PLAYER_IMAGE_PATH)).convert_alpha()
            return pygame.transform.smoothscale(image, (Player.WIDTH, Player.HEIGHT))
        except (pygame.error, FileNotFoundError):
            placeholder = pygame.Surface((Player.WIDTH, Player.HEIGHT))
            placeholder.fill(PLAYER_COLOR)
            return placeholder
