"""Entry point for Echo Shard prototype."""
from __future__ import annotations

from pathlib import Path
import sys

import pygame

if __package__ in (None, ""):
    package_root = Path(__file__).resolve().parent
    parent_dir = package_root.parent
    if str(parent_dir) not in sys.path:
        sys.path.insert(0, str(parent_dir))
    from echo_shard.settings import (
        BACKGROUND_MUSIC_PATH,
        BLACK,
        FPS,
        HEIGHT,
        JUMP_SFX_PATH,
        WIDTH,
    )
    from echo_shard.src.level import Level
    from echo_shard.src.player import Player
else:
    from .settings import (
        BACKGROUND_MUSIC_PATH,
        BLACK,
        FPS,
        HEIGHT,
        JUMP_SFX_PATH,
        WIDTH,
    )
    from .src.level import Level
    from .src.player import Player


class Game:
    """High level game controller."""

    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Echo Shard")
        self.clock = pygame.time.Clock()
        self.running = True
        self.playing = False

        self.level_dir = Path(__file__).with_name("levels")
        self.level_files = sorted(self.level_dir.glob("*.txt"))
        if not self.level_files:
            raise FileNotFoundError(f"No level files found in {self.level_dir}")
        self.current_level_index = 0

        self.audio_enabled = True
        try:
            pygame.mixer.init()
        except pygame.error:
            self.audio_enabled = False

        self.jump_sound: pygame.mixer.Sound | None = None
        if self.audio_enabled:
            self._load_audio_assets()

        self.level: Level | None = None
        self.player: Player | None = None

    def new(self) -> None:
        self._load_level(self.current_level_index)

    def run(self) -> None:
        assert self.player is not None and self.level is not None
        while self.playing:
            self.dt = self.clock.tick(FPS) / 1000
            self.events()
            self.update()
            self.draw()

    def _load_level(self, index: int) -> None:
        level_path = self.level_files[index % len(self.level_files)]
        self.current_level_index = index % len(self.level_files)

        self.level = Level(level_path)
        spawn_x = int(self.level.player_spawn.x)
        spawn_y = int(self.level.player_spawn.y)
        self.player = Player((spawn_x, spawn_y), jump_sound=self.jump_sound)
        pygame.display.set_caption(f"Echo Shard - {level_path.stem}")
        self.playing = True

    def _reload_current_level(self) -> None:
        self._load_level(self.current_level_index)

    def update(self) -> None:
        assert self.player is not None and self.level is not None
        keys = pygame.key.get_pressed()
        self.player.update(keys, self.level.tiles)
        self.level.update()
        self.level.center_camera_on(self.player.rect)

    def events(self) -> None:
        assert self.player is not None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.playing = False
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.playing = False
                    self.running = False
                elif event.key in (pygame.K_SPACE, pygame.K_w, pygame.K_UP):
                    self.player.trigger_jump_buffer()
                elif event.key == pygame.K_r:
                    self._reload_current_level()
                elif event.key == pygame.K_LEFTBRACKET:
                    self._load_level(self.current_level_index - 1)
                elif event.key == pygame.K_RIGHTBRACKET:
                    self._load_level(self.current_level_index + 1)
                elif pygame.K_1 <= event.key <= pygame.K_9:
                    target_index = event.key - pygame.K_1
                    if target_index < len(self.level_files):
                        self._load_level(target_index)

    def _load_audio_assets(self) -> None:
        if BACKGROUND_MUSIC_PATH.exists():
            try:
                pygame.mixer.music.load(str(BACKGROUND_MUSIC_PATH))
                pygame.mixer.music.set_volume(0.4)
                pygame.mixer.music.play(-1)
            except pygame.error:
                pass
        if JUMP_SFX_PATH.exists():
            try:
                self.jump_sound = pygame.mixer.Sound(str(JUMP_SFX_PATH))
            except pygame.error:
                self.jump_sound = None

    def draw(self) -> None:
        assert self.player is not None and self.level is not None
        self.screen.fill(BLACK)
        self.level.draw(self.screen, self.level.tiles)
        self.level.draw(self.screen, self.level.enemies)
        self.level.draw(self.screen, [self.player])
        pygame.display.flip()

    def show_start_screen(self) -> None:  # pragma: no cover - placeholder for future screens
        pass

    def show_go_screen(self) -> None:  # pragma: no cover - placeholder
        pass


def main() -> None:
    game = Game()
    while game.running:
        game.show_start_screen()
        game.new()
        game.run()
        game.show_go_screen()
    pygame.quit()


if __name__ == "__main__":
    main()
