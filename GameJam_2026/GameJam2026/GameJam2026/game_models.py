"""Small reusable data models for characters, items and quests.

These classes intentionally contain no Pygame code, so game logic and tests can
use them independently of the rendering layer.
"""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class CharacterModel:
    character_id: str
    name: str
    role: str = "npc"
    dialogue: str = ""


@dataclass
class ItemModel:
    item_id: str
    name: str
    description: str = ""
    stackable: bool = False
    quantity: int = 1


@dataclass
class QuestObjective:
    objective_id: str
    title: str
    description: str = ""
    completed: bool = False


@dataclass
class QuestModel:
    quest_id: str
    title: str
    objectives: list[QuestObjective] = field(default_factory=list)

    @property
    def completed_count(self) -> int:
        return sum(objective.completed for objective in self.objectives)

    @property
    def is_completed(self) -> bool:
        return bool(self.objectives) and self.completed_count == len(self.objectives)

    @property
    def progress(self) -> float:
        if not self.objectives:
            return 0.0
        return self.completed_count / len(self.objectives)
