"""Procedural 2D pixel-art style sprites for The Last Light.

All sprites are drawn with Pygame primitives, so no external image packs are
required. Each function accepts a target Surface and a destination Rect.
"""
import pygame


def _shadow(surface, rect, radius=8):
    pygame.draw.ellipse(surface, (28, 27, 31), rect.inflate(8, 7))


def draw_bathtub(surface, rect):
    _shadow(surface, rect)
    outer = rect.inflate(-2, -2)
    pygame.draw.rect(surface, (52, 65, 75), outer, border_radius=18)
    pygame.draw.rect(surface, (224, 230, 229), outer.inflate(-7, -7), border_radius=16)
    inner = outer.inflate(-19, -18)
    pygame.draw.rect(surface, (95, 157, 177), inner, border_radius=14)
    pygame.draw.rect(surface, (166, 211, 218), inner.inflate(-8, -8), border_radius=12)
    pygame.draw.line(surface, (216, 242, 240), (inner.x+12, inner.y+8),
                     (inner.right-14, inner.y+8), 3)
    # Drain and tap
    pygame.draw.circle(surface, (54, 91, 108), (inner.centerx, inner.bottom-12), 5)
    pygame.draw.circle(surface, (190, 211, 211), (inner.centerx, inner.bottom-12), 3)
    tap_x, tap_y = outer.right-19, outer.y+15
    pygame.draw.circle(surface, (125, 139, 145), (tap_x, tap_y), 6)
    pygame.draw.line(surface, (205, 215, 213), (tap_x, tap_y+3), (tap_x, tap_y+15), 4)
    for x in (outer.x+12, outer.right-12):
        pygame.draw.circle(surface, (110, 119, 122), (x, outer.bottom-8), 3)


def draw_sink(surface, rect):
    _shadow(surface, rect, 7)
    pygame.draw.rect(surface, (67, 75, 79), rect, border_radius=12)
    basin = rect.inflate(-9, -9)
    pygame.draw.rect(surface, (229, 232, 224), basin, border_radius=11)
    pygame.draw.ellipse(surface, (119, 166, 174), basin.inflate(-18, -15))
    pygame.draw.ellipse(surface, (190, 218, 216), basin.inflate(-27, -23), 2)
    pygame.draw.circle(surface, (77, 104, 111), basin.center, 4)
    pygame.draw.arc(surface, (174, 185, 183),
                    pygame.Rect(rect.centerx-9, rect.y+3, 18, 19), 0, 3.14, 4)


def draw_toilet(surface, rect):
    _shadow(surface, rect)
    tank = pygame.Rect(rect.x+rect.width//4, rect.y+2, rect.width//2, rect.height//3)
    pygame.draw.rect(surface, (190, 201, 199), tank, border_radius=7)
    pygame.draw.rect(surface, (241, 241, 231), tank.inflate(-5, -5), border_radius=5)
    pygame.draw.ellipse(surface, (69, 84, 88), rect.inflate(-3, -2))
    bowl = rect.inflate(-10, -8)
    pygame.draw.ellipse(surface, (226, 232, 224), bowl)
    seat = bowl.inflate(-9, -12)
    pygame.draw.ellipse(surface, (160, 185, 187), seat)
    pygame.draw.ellipse(surface, (241, 244, 235), seat.inflate(-5, -5))
    pygame.draw.ellipse(surface, (95, 149, 163), seat.inflate(-13, -17))


def draw_toy(surface, rect, toy_name):
    """Draw a recognizable individual toy based on its Polish item name."""
    _shadow(surface, rect, 4)
    name = toy_name.lower()
    if "klocek" in name:
        pygame.draw.rect(surface, (115, 34, 39), rect.move(2, 3), border_radius=5)
        pygame.draw.rect(surface, (210, 54, 58), rect, border_radius=5)
        pygame.draw.rect(surface, (247, 118, 105), rect.inflate(-7, -7), 2, border_radius=3)
        stud = max(4, min(rect.width, rect.height)//7)
        for px in (rect.x+rect.width//3, rect.x+2*rect.width//3):
            pygame.draw.circle(surface, (242, 123, 108), (px, rect.y+5), stud//2)
    elif "samochodzik" in name:
        body = pygame.Rect(rect.x+1, rect.y+rect.height//3, rect.width-2, rect.height//2)
        pygame.draw.rect(surface, (36, 68, 128), body.move(1, 3), border_radius=6)
        pygame.draw.rect(surface, (57, 123, 211), body, border_radius=6)
        roof = pygame.Rect(rect.x+rect.width//4, rect.y+2, rect.width//2, rect.height//2)
        pygame.draw.rect(surface, (100, 183, 231), roof, border_radius=5)
        pygame.draw.line(surface, (203, 236, 246), (roof.x+4, roof.y+3), (roof.right-4, roof.y+3), 2)
        for wx in (rect.x+rect.width//4, rect.right-rect.width//4):
            pygame.draw.circle(surface, (28, 31, 39), (wx, rect.bottom-2), max(4, rect.height//6))
            pygame.draw.circle(surface, (174, 184, 188), (wx, rect.bottom-2), max(2, rect.height//12))
    elif "piłka" in name or "pilka" in name:
        radius = min(rect.width, rect.height)//2 - 1
        pygame.draw.circle(surface, (31, 104, 58), rect.center, radius)
        pygame.draw.circle(surface, (70, 190, 100), rect.center, radius-2)
        pygame.draw.arc(surface, (184, 239, 154), rect.inflate(-8, -8), .4, 2.8, 3)
        pygame.draw.arc(surface, (33, 125, 69), rect.inflate(-8, -8), 3.5, 5.9, 3)
        pygame.draw.circle(surface, (209, 247, 178), (rect.centerx-5, rect.centery-6), max(2, radius//5))
    elif "miś" in name or "mis" in name:
        cx, cy = rect.center
        r = max(5, min(rect.width, rect.height)//5)
        pygame.draw.circle(surface, (116, 77, 39), (cx-r, cy-r), r)
        pygame.draw.circle(surface, (116, 77, 39), (cx+r, cy-r), r)
        pygame.draw.ellipse(surface, (168, 119, 62), rect.inflate(-7, -4))
        pygame.draw.circle(surface, (185, 139, 79), (cx, cy-r//2), r+3)
        pygame.draw.ellipse(surface, (226, 190, 135), (cx-r//2, cy, r, r//2+3))
        pygame.draw.circle(surface, (48, 39, 34), (cx-3, cy-r//2), 2)
        pygame.draw.circle(surface, (48, 39, 34), (cx+3, cy-r//2), 2)
        pygame.draw.circle(surface, (67, 45, 37), (cx, cy+2), 2)
    elif "książka" in name or "ksiazka" in name:
        pygame.draw.rect(surface, (65, 39, 99), rect.move(2, 3), border_radius=3)
        pygame.draw.rect(surface, (133, 71, 177), rect, border_radius=3)
        pygame.draw.rect(surface, (203, 158, 221), rect.inflate(-7, -6), 1, border_radius=2)
        pygame.draw.line(surface, (239, 211, 246), (rect.x+7, rect.y+5), (rect.x+7, rect.bottom-5), 2)
        pygame.draw.circle(surface, (247, 215, 124), rect.center, max(3, min(rect.size)//7), 1)
    else:
        pygame.draw.rect(surface, (180, 90, 90), rect, border_radius=5)
        pygame.draw.rect(surface, (245, 220, 190), rect, 2, border_radius=5)


def draw_toy_box(surface, rect):
    _shadow(surface, rect, 6)
    pygame.draw.rect(surface, (75, 45, 29), rect, border_radius=5)
    body = pygame.Rect(rect.x+3, rect.y+rect.height//4, rect.width-6, rect.height*3//4-3)
    pygame.draw.rect(surface, (139, 86, 47), body, border_radius=4)
    pygame.draw.rect(surface, (192, 133, 75), body, 3, border_radius=4)
    lid = pygame.Rect(rect.x, rect.y+2, rect.width, rect.height//3)
    pygame.draw.rect(surface, (171, 111, 58), lid, border_radius=5)
    pygame.draw.rect(surface, (220, 169, 104), lid, 2, border_radius=5)
    pygame.draw.line(surface, (104, 62, 35), (lid.x+7, lid.centery), (lid.right-7, lid.centery), 2)
    handle = pygame.Rect(rect.centerx-7, lid.centery-3, 14, 7)
    pygame.draw.rect(surface, (81, 52, 35), handle, border_radius=3)


def draw_key(surface, rect):
    cx, cy = rect.x + rect.width//3, rect.centery
    gold = (255, 207, 72)
    dark = (126, 79, 24)
    pygame.draw.circle(surface, dark, (cx, cy+1), max(7, rect.height//2), 5)
    pygame.draw.circle(surface, gold, (cx, cy), max(6, rect.height//2-1), 3)
    pygame.draw.line(surface, dark, (cx+7, cy+2), (rect.right, cy+2), 6)
    pygame.draw.line(surface, gold, (cx+7, cy), (rect.right, cy), 4)
    pygame.draw.line(surface, gold, (rect.right-7, cy), (rect.right-7, cy+7), 3)
    pygame.draw.line(surface, gold, (rect.right-2, cy), (rect.right-2, cy+5), 3)


def draw_flashlight(surface, rect):
    _shadow(surface, rect, 3)
    body = pygame.Rect(rect.x+rect.width//4, rect.y+rect.height//3, rect.width//2, rect.height//3)
    pygame.draw.rect(surface, (48, 56, 64), body, border_radius=4)
    pygame.draw.rect(surface, (117, 132, 141), body, 2, border_radius=4)
    head = pygame.Rect(rect.x+2, rect.y+rect.height//4, rect.width//3, rect.height//2)
    pygame.draw.rect(surface, (73, 83, 91), head, border_radius=4)
    pygame.draw.ellipse(surface, (255, 225, 133), head.inflate(-3, -3))
    pygame.draw.line(surface, (186, 199, 199), (body.x+4, body.y+3), (body.right-4, body.y+3), 2)


def draw_meal(surface, rect, cooked=False):
    _shadow(surface, rect, 3)
    pygame.draw.ellipse(surface, (203, 211, 211), rect)
    plate = rect.inflate(-5, -5)
    pygame.draw.ellipse(surface, (245, 242, 226), plate)
    pygame.draw.ellipse(surface, (178, 191, 190), plate, 2)
    food = plate.inflate(-12, -10)
    if cooked:
        pygame.draw.ellipse(surface, (154, 91, 47), food)
        pygame.draw.ellipse(surface, (215, 151, 70), food.inflate(-7, -7))
        pygame.draw.circle(surface, (82, 142, 70), (food.centerx-5, food.centery-3), 4)
        pygame.draw.circle(surface, (95, 158, 79), (food.centerx+7, food.centery+4), 3)
    else:
        pygame.draw.ellipse(surface, (197, 117, 83), food)
        pygame.draw.ellipse(surface, (235, 174, 124), food.inflate(-8, -7))
        pygame.draw.circle(surface, (230, 205, 126), (food.centerx, food.centery), 4)


def draw_item_icon(surface, rect, item_id):
    """Compact inventory icon. Uses the same recognizable art as world objects."""
    item_id = item_id or ""
    if item_id.startswith("toy_"):
        names = {"toy_1":"czerwony klocek", "toy_2":"niebieski samochodzik",
                 "toy_3":"zielona piłka", "toy_4":"żółty miś", "toy_5":"fioletowa książka"}
        draw_toy(surface, rect, names.get(item_id, "zabawka"))
    elif "key" in item_id:
        draw_key(surface, rect)
    elif item_id == "flashlight":
        draw_flashlight(surface, rect)
    elif item_id.startswith("dinner_"):
        draw_meal(surface, rect, cooked=item_id == "dinner_cooked")
