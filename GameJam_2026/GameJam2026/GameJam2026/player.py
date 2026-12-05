import pygame

from asset_loader import load_image


class Player:
    def __init__(self, x, y, width=40, height=60, color=(50, 150, 255), speed=5):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.outline = tuple(max(0, c - 70) for c in color)
        self.speed = speed
        self._sprite = load_image("characters", "player.png",
                                  size=(width, height), fallback_size=(width, height),
                                  fallback_color=color, label="YOU")

    def move(self, dx, dy, bounds):
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed
        self.rect.clamp_ip(bounds)

    def draw(self, screen, camera_x=0, grounded_scale=1.0):
        rect = self.rect.move(-camera_x, 0)
        if grounded_scale == 1.0:
            screen.blit(self._sprite, rect)
            return

        # Side-view sprites can contain transparent padding around the artwork.
        # Crop it before scaling, then anchor the visible feet to the floor.
        visible = self._sprite.get_bounding_rect()
        if visible.width <= 0 or visible.height <= 0:
            return
        sprite = self._sprite.subsurface(visible)
        size = (max(1, round(rect.width * grounded_scale)),
                max(1, round(rect.height * grounded_scale)))
        sprite = pygame.transform.smoothscale(sprite, size)
        screen.blit(sprite, (rect.centerx - size[0] // 2, rect.bottom - size[1]))
