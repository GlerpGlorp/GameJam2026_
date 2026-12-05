"""Pure room-scoped quest objective selection (no Pygame dependency)."""


def get_room_tasks(quest_state, room_id=None):
    """Return pending objectives for exactly one room; completed work is omitted."""
    held = quest_state.get("hand_item")
    if room_id == "kitchen":
        if quest_state.get("meal_delivered") or held == "dinner_cooked":
            return []
        if held == "dinner_raw":
            return [("Włóż kolację do mikrofalówki", False)]
        if quest_state.get("meal_ready"):
            return [("Odbierz gotową kolację", False)]
        if quest_state.get("meal_cooking"):
            return [("Poczekaj, aż kolacja się podgrzeje", False)]
        return [("Wyjmij kolację z lodówki", False)]
    if room_id == "my_room":
        deposited = len(quest_state.get("toys_deposited", set()))
        if quest_state.get("toys_delivered") or deposited >= 5:
            return []
        if held and str(held).startswith("toy_"):
            return [(f"Odłóż zabawkę do pudełka ({deposited}/5)", False)]
        return [(f"Zbierz i odłóż 5 zabawek ({deposited}/5)", False)]
    if room_id == "brothers_room":
        if quest_state.get("meal_delivered"):
            return []
        if held == "dinner_cooked" or quest_state.get("meal_ready"):
            return [("Zanieś kolację bratu", False)]
        return [("Przynieś bratu przygotowaną kolację", False)]
    if room_id == "study":
        if quest_state.get("basement_key") or quest_state.get("family_photo_seen"):
            return []
        return [("Sprawdź biurko ojca i znajdź klucz", False)]
    if room_id == "living_room":  # This room is renamed Piwnica at runtime.
        if quest_state.get("fuse_box_opened"):
            return []
        return [("Sprawdź skrzynkę bezpieczników", False)]
    if room_id == "bathroom":
        if not quest_state.get("has_key"):
            return [("Znajdź klucz do gabinetu", False)]
        if (quest_state.get("meal_delivered") and quest_state.get("toys_delivered")
                and not quest_state.get("bathroom_done")):
            return [("Skorzystaj z toalety na dole", False)]
        return []
    return []
