"""Subtle 2D room props to make interiors feel lived-in without clutter."""
import pygame
import types


def _draw_plant(screen, x, y, scale=1):
    pot = pygame.Rect(x, y + 18*scale, 22*scale, 17*scale)
    pygame.draw.ellipse(screen, (91, 52, 34), pot)
    pygame.draw.ellipse(screen, (164, 91, 54), pot.inflate(-3*scale, -3*scale))
    for dx, dy, color in [(-7, 7, (62, 119, 72)), (0, 0, (73, 145, 83)), (8, 8, (48, 105, 66))]:
        pygame.draw.ellipse(screen, color, (x + (10+dx)*scale, y + dy*scale, 13*scale, 19*scale))


def _draw_rug(screen, rect, color):
    pygame.draw.rect(screen, (45, 37, 34), rect.move(2, 3), border_radius=8)
    pygame.draw.rect(screen, color, rect, border_radius=8)
    pygame.draw.rect(screen, tuple(min(255, c+28) for c in color), rect.inflate(-12, -10), 2, border_radius=6)


def apply_room_decorations(top):
    original_draw = top.draw

    def draw_decorated(self, screen):
        original_draw(screen)
        room = self.room_id
        if room == "my_room":
            _draw_rug(screen, pygame.Rect(115, 565, 235, 105), (94, 65, 92))
            _draw_plant(screen, 90, 145)
            pygame.draw.rect(screen, (105, 73, 48), (610, 300, 90, 58), border_radius=4)
            pygame.draw.rect(screen, (205, 188, 145), (620, 307, 70, 38), 2)
        elif room == "brothers_room":
            _draw_rug(screen, pygame.Rect(390, 570, 175, 85), (55, 76, 105))
            _draw_plant(screen, 90, 145)
            pygame.draw.rect(screen, (75, 91, 120), (420, 120, 95, 62), border_radius=3)
            pygame.draw.line(screen, (170, 190, 210), (430, 165), (505, 135), 3)
        elif room == "parents_room":
            _draw_rug(screen, pygame.Rect(430, 510, 210, 115), (105, 76, 65))
            _draw_plant(screen, 590, 120)
            pygame.draw.rect(screen, (105, 69, 48), (470, 160, 90, 55), border_radius=4)
            pygame.draw.circle(screen, (220, 195, 135), (515, 187), 17, 3)
        elif room == "living_room":
            _draw_rug(screen, pygame.Rect(390, 420, 170, 95), (73, 88, 75))
            _draw_plant(screen, 690, 390)
            pygame.draw.rect(screen, (105, 70, 45), (115, 150, 100, 58), border_radius=3)
            pygame.draw.rect(screen, (205, 188, 150), (123, 158, 84, 42), 2)
        elif room == "kitchen":
            _draw_rug(screen, pygame.Rect(330, 555, 170, 65), (100, 74, 54))
            pygame.draw.rect(screen, (205, 190, 155), (350, 250, 85, 55), border_radius=4)
            pygame.draw.circle(screen, (150, 75, 55), (370, 278), 8)
            pygame.draw.circle(screen, (75, 125, 75), (400, 278), 8)
        elif room in ("bathroom", "upstairs_bathroom"):
            pygame.draw.rect(screen, (155, 185, 190), (400, 300, 100, 12), border_radius=5)
            for x in (410, 440, 470):
                pygame.draw.circle(screen, (210, 225, 225), (x, 306), 3)
        elif room == "study":
            _draw_rug(screen, pygame.Rect(350, 590, 150, 70), (62, 74, 88))
            _draw_plant(screen, 360, 140)
            pygame.draw.rect(screen, (93, 65, 46), (150, 150, 80, 52), border_radius=3)
            pygame.draw.rect(screen, (195, 178, 135), (157, 157, 66, 38), 2)

    top.draw = types.MethodType(draw_decorated, top)
