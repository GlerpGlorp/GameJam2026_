import unittest

from game_models import CharacterModel, ItemModel, QuestModel, QuestObjective


class GameModelTests(unittest.TestCase):
    def test_character_and_item_models_keep_basic_data(self):
        character = CharacterModel("brother", "Brat", role="family")
        item = ItemModel("toy_car", "Niebieski samochodzik")
        self.assertEqual("Brat", character.name)
        self.assertEqual("Niebieski samochodzik", item.name)

    def test_quest_progress_and_completion(self):
        quest = QuestModel("intro", "Początek", [
            QuestObjective("a", "Znajdź klucz", completed=True),
            QuestObjective("b", "Otwórz drzwi", completed=False),
        ])
        self.assertEqual(1, quest.completed_count)
        self.assertEqual(0.5, quest.progress)
        self.assertFalse(quest.is_completed)
        quest.objectives[1].completed = True
        self.assertTrue(quest.is_completed)
        self.assertEqual(1.0, quest.progress)


if __name__ == "__main__":
    unittest.main()
