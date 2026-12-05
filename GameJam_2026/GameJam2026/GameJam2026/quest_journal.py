"""Quest journal overlay shown when the player presses Q."""
import pygame

from game_models import QuestModel, QuestObjective


def build_main_quest(state):
    objectives = [
        QuestObjective(
            "dinner", "Przygotuj i zanieś kolację bratu",
            "Wyjmij posiłek z lodówki, podgrzej go i dostarcz bratu.",
            bool(state.get("meal_delivered")),
        ),
        QuestObjective(
            "toys", "Zbierz i odłóż pięć zabawek",
            "Znajdź zabawki w swoim pokoju i włóż je do pudełka.",
            bool(state.get("toys_delivered") or len(state.get("toys_deposited", set())) >= 5),
        ),
        QuestObjective(
            "study", "Sprawdź gabinet ojca",
            "Znajdź klucz za rodzinnym zdjęciem.",
            bool(state.get("basement_key") or state.get("basement_unlocked")
                 or state.get("fuse_box_opened")),
        ),
        QuestObjective(
            "basement", "Sprawdź skrzynkę bezpieczników",
            "Otwórz skrzynkę w piwnicy i sprawdź, co się stało.",
            bool(state.get("fuse_box_opened")),
        ),
        QuestObjective(
            "bathroom", "Dokończ ostatnie zadanie",
            "Wróć do łazienki, gdy odblokujesz ten etap.",
            bool(state.get("bathroom_done")),
        ),
    ]
    return QuestModel("main_story", "Dziennik zadań", objectives)


def draw_quest_journal(screen, state):
    quest = build_main_quest(state)
    width = min(570, screen.get_width() - 48)
    height = 390
    panel = pygame.Surface((width, height), pygame.SRCALPHA)
    pygame.draw.rect(panel, (12, 14, 20, 242), panel.get_rect(), border_radius=16)
    pygame.draw.rect(panel, (183, 153, 94, 255), panel.get_rect(), 2, border_radius=16)

    title_font = pygame.font.SysFont("dejavusans", 27, bold=True)
    body_font = pygame.font.SysFont("dejavusans", 17)
    small_font = pygame.font.SysFont("dejavusans", 14)
    gold = (255, 220, 145)
    panel.blit(title_font.render(quest.title, True, gold), (24, 20))
    panel.blit(small_font.render("Q — zamknij dziennik", True, (170, 175, 185)),
               (24, 55))

    progress = quest.progress
    count_text = f"{quest.completed_count}/{len(quest.objectives)} ukończonych"
    panel.blit(body_font.render(count_text, True, (235, 235, 235)), (24, 88))
    bar = pygame.Rect(24, 116, width - 48, 12)
    pygame.draw.rect(panel, (55, 59, 68), bar, border_radius=6)
    fill = bar.copy()
    fill.width = int(bar.width * progress)
    if fill.width:
        pygame.draw.rect(panel, (117, 184, 128), fill, border_radius=6)

    y = 150
    for objective in quest.objectives:
        color = (145, 220, 155) if objective.completed else (245, 245, 245)
        marker = "✓" if objective.completed else "○"
        panel.blit(body_font.render(marker, True, color), (25, y))
        panel.blit(body_font.render(objective.title, True, color), (53, y))
        panel.blit(small_font.render(objective.description, True, (175, 181, 190)),
                   (53, y + 24))
        y += 47

    screen.blit(panel, panel.get_rect(center=screen.get_rect().center))
