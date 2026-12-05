"""Centralized, optional PNG asset loading with alpha, scaling and caching.

Place files in assets/images/<category>/ and request them by filename. Missing
files return a generated placeholder so the game remains playable with empty
asset folders. Cache keys include size and fallback colour.
"""
from pathlib import Path
import pygame

ASSET_ROOT = Path(__file__).resolve().parent / "assets"
IMAGE_ROOT = ASSET_ROOT / "images"
_CACHE = {}
_MISSING = set()


def load_image(category, filename, size=None, fallback_size=(48, 48),
               fallback_color=(170, 80, 110), label=None):
    """Load a transparent PNG, optionally scale it, and cache the result.

    Args:
        category: one of characters, furniture, rooms, objects, ui.
        filename: PNG filename relative to that category folder.
        size: optional (width, height) target size.
        fallback_size: dimensions used when the PNG is missing or invalid.
        fallback_color: base colour for the generated placeholder.
        label: optional short label rendered on the fallback graphic.
    """
    path = (IMAGE_ROOT / str(category) / str(filename)).resolve()
    key = (str(path), tuple(size) if size else None,
           tuple(fallback_size), tuple(fallback_color), label)
    if key in _CACHE:
        return _CACHE[key]

    image = None
    try:
        if path.is_file():
            image = pygame.image.load(str(path)).convert_alpha()
            if size:
                image = pygame.transform.smoothscale(image, tuple(map(int, size)))
        else:
            _MISSING.add(str(path))
    except (pygame.error, OSError, ValueError):
        _MISSING.add(str(path))
        image = None

    if image is None:
        width, height = size or fallback_size
        width, height = max(1, int(width)), max(1, int(height))
        image = pygame.Surface((width, height), pygame.SRCALPHA)
        image.fill((0, 0, 0, 0))
        inset = max(2, min(width, height) // 12)
        body = pygame.Rect(inset, inset, max(1, width - inset * 2),
                           max(1, height - inset * 2))
        pygame.draw.rect(image, (*fallback_color, 235), body, border_radius=max(3, inset * 2))
        pygame.draw.rect(image, (235, 220, 205, 255), body, 2,
                         border_radius=max(3, inset * 2))
        if label:
            font = pygame.font.Font(None, max(12, min(18, height // 2)))
            text = font.render(str(label)[:8], True, (255, 245, 235))
            image.blit(text, text.get_rect(center=body.center))
    _CACHE[key] = image
    return image


def clear_image_cache():
    """Clear cached surfaces (useful when hot-reloading art during development)."""
    _CACHE.clear()


def missing_assets():
    """Return paths which were requested but could not be loaded."""
    return tuple(sorted(_MISSING))
