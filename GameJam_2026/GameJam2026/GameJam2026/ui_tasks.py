import pygame

from quest_tasks import get_room_tasks

TASK_FONT_SIZE = 23
PANEL_WIDTH = 280
PANEL_TOP = 92          # full list (corridor)
COMPACT_TOP = 8         # one-line version (rooms) - sits above the furniture
PANEL_MARGIN = 15
PAD = 12

GOLD = (255, 225, 130)
DONE_GREEN = (150, 240, 150)

_fonts = {}
_surfaces = {}  # compact flag -> built panel surface
_progress = {"tasks": None, "created_at": None, "changed_at": -10_000}


def _font(size):
    if size not in _fonts:
        _fonts[size] = pygame.font.SysFont("dejavusans", size)
    return _fonts[size]


def _wrap(text, font, max_width):
    lines, current = [], ""
    for word in text.split(" "):
        trial = f"{current} {word}".strip()
        if font.size(trial)[0] <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def _tasks(quest_state, room_id=None):
    return get_room_tasks(quest_state, room_id)


def _panel_surface(size, alpha=215):
    surface = pygame.Surface(size, pygame.SRCALPHA)
    rect = surface.get_rect()
    pygame.draw.rect(surface, (12, 12, 15, alpha), rect, border_radius=10)
    pygame.draw.rect(surface, (150, 150, 150, 255), rect, 2, border_radius=10)
    return surface


def _checkbox(surface, topleft, done):
    box = pygame.Rect(topleft, (15, 15))
    color = DONE_GREEN if done else (205, 205, 205)
    pygame.draw.rect(surface, color, box, 2, border_radius=3)
    if done:
        pygame.draw.lines(surface, color, False, [
            (box.x + 3, box.centery), (box.x + 6, box.bottom - 4),
            (box.right - 3, box.y + 3)], 3)


def _build_full(tasks):
    """Whole checklist on its own semi-transparent Surface."""
    font = _font(TASK_FONT_SIZE)
    title_font = _font(TASK_FONT_SIZE + 3)
    line_h = font.get_linesize()
    text_w = PANEL_WIDTH - PAD * 2 - 26

    blocks = [_wrap(text, font, text_w) for text, _done in tasks]
    height = (PAD * 2 + title_font.get_linesize() + 8
              + sum(len(block) * line_h + 7 for block in blocks))

    surface = _panel_surface((PANEL_WIDTH, height))
    surface.blit(title_font.render("ZADANIA", True, GOLD), (PAD, PAD))
    y = PAD + title_font.get_linesize()
    pygame.draw.line(surface, (255, 225, 130, 110), (PAD, y + 2), (PANEL_WIDTH - PAD, y + 2), 1)
    y += 8

    for block, (_text, done) in zip(blocks, tasks):
        _checkbox(surface, (PAD, y + 1), done)
        color = (150, 150, 150) if done else (245, 245, 245)
        for i, line in enumerate(block):
            label = font.render(line, True, color)
            pos = (PAD + 26, y + i * line_h)
            surface.blit(label, pos)
            if done:  # strike through finished tasks
                mid = pos[1] + label.get_height() // 2
                pygame.draw.line(surface, color, (pos[0], mid),
                                 (pos[0] + label.get_width(), mid), 1)
        y += len(block) * line_h + 7
    return surface


def _build_compact(tasks):
    """One line: the current task and a done/total counter (used inside rooms)."""
    font = _font(TASK_FONT_SIZE)
    done_count = sum(1 for _text, done in tasks if done)
    pending = [text for text, done in tasks if not done]
    text = pending[0] if pending else "Wszystko gotowe"

    counter = font.render(f"{done_count}/{len(tasks)}", True, GOLD)
    max_w = PANEL_WIDTH - PAD * 2 - 26 - counter.get_width() - 8
    if font.size(text)[0] > max_w:
        while font.size(text + "...")[0] > max_w and len(text) > 1:
            text = text[:-1]
        text += "..."

    height = font.get_linesize() + 16
    surface = _panel_surface((PANEL_WIDTH, height), alpha=200)
    _checkbox(surface, (PAD, height // 2 - 7), not pending)
    label = font.render(text, True, (245, 245, 245))
    surface.blit(label, (PAD + 26, height // 2 - label.get_height() // 2))
    surface.blit(counter, (PANEL_WIDTH - PAD - counter.get_width(),
                           height // 2 - counter.get_height() // 2))
    # A thin progress strip makes the current room's completion visible at a glance.
    progress = done_count / max(1, len(tasks))
    bar = pygame.Rect(PAD, height - 4, PANEL_WIDTH - PAD * 2, 3)
    pygame.draw.rect(surface, (65, 68, 74), bar, border_radius=2)
    fill = bar.copy()
    fill.width = int(bar.width * progress)
    if fill.width:
        pygame.draw.rect(surface, DONE_GREEN, fill, border_radius=2)
    return surface


def draw_task_list(screen, quest_state, compact=False, room_id=None):
    """Objectives panel. compact=False: full list. compact=True: one line."""
    tasks = _tasks(quest_state, room_id)
    if not tasks:
        return
    now = pygame.time.get_ticks()
    key = (room_id, tuple(tasks))

    if key != _progress["tasks"]:
        if _progress["tasks"] is None:
            _progress["created_at"] = now
        else:
            _progress["changed_at"] = now  # a task was completed or a new one appeared
        _progress["tasks"] = key
        _surfaces.clear()

    if compact not in _surfaces:
        _surfaces[compact] = _build_compact(tasks) if compact else _build_full(tasks)
    surface = _surfaces[compact]

    surface.set_alpha(int(255 * min(1.0, (now - _progress["created_at"]) / 400)))
    rect = surface.get_rect(topright=(screen.get_width() - PANEL_MARGIN,
                                      COMPACT_TOP if compact else PANEL_TOP))
    screen.blit(surface, rect)

    # Brief blinking highlight when the list changes.
    if now - _progress["changed_at"] < 1500 and (now // 150) % 2 == 0:
        pygame.draw.rect(screen, (255, 215, 90), rect.inflate(6, 6), 3, border_radius=12)


def draw_hud_label(screen, font, text, color=(255, 255, 255), **anchor):
    """Text on a small translucent rounded panel.

    Position it with a Rect anchor keyword, e.g. topleft=(14, 12) or bottomright=(782, 784).
    """
    label = font.render(text, True, color)
    panel = _panel_surface((label.get_width() + 24, label.get_height() + 12), alpha=190)
    panel.blit(label, (12, 6))
    screen.blit(panel, panel.get_rect(**anchor))
