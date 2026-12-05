import unittest
from quest_tasks import get_room_tasks


class RoomTaskTests(unittest.TestCase):
    def setUp(self):
        self.state = {
            "meal_delivered": False, "meal_ready": False, "meal_cooking": False,
            "dinner_raw_collected": False, "hand_item": None,
            "toys_deposited": set(), "toys_delivered": False,
            "office_seen": False, "family_photo_seen": False,
            "basement_key": False, "fuse_box_opened": False,
            "has_key": False, "bathroom_done": False,
        }

    def test_room_scope_never_leaks_other_objectives(self):
        self.assertIn("lodówki", get_room_tasks(self.state, "kitchen")[0][0])
        self.assertIn("zabawek", get_room_tasks(self.state, "my_room")[0][0])
        self.assertIn("bezpieczników", get_room_tasks(self.state, "living_room")[0][0])
        self.assertEqual([], get_room_tasks(self.state, "parents_room"))

    def test_kitchen_progress_changes_immediately(self):
        self.state["hand_item"] = "dinner_raw"
        self.assertIn("mikrofalówki", get_room_tasks(self.state, "kitchen")[0][0])
        self.state["hand_item"] = None
        self.state["meal_cooking"] = True
        self.assertIn("podgrzeje", get_room_tasks(self.state, "kitchen")[0][0])
        self.state["meal_cooking"] = False
        self.state["meal_ready"] = True
        self.assertIn("Odbierz", get_room_tasks(self.state, "kitchen")[0][0])
        self.state["hand_item"] = "dinner_cooked"
        self.assertEqual([], get_room_tasks(self.state, "kitchen"))

    def test_toy_deposit_counter_and_completion(self):
        self.state["toys_deposited"] = {"a", "b", "c"}
        self.assertIn("3/5", get_room_tasks(self.state, "my_room")[0][0])
        self.state["toys_deposited"] = {"a", "b", "c", "d", "e"}
        self.state["toys_delivered"] = True
        self.assertEqual([], get_room_tasks(self.state, "my_room"))

    def test_bathroom_objective_is_gated(self):
        self.assertIn("klucz", get_room_tasks(self.state, "bathroom")[0][0])
        self.state["has_key"] = True
        self.assertEqual([], get_room_tasks(self.state, "bathroom"))
        self.state["meal_delivered"] = True
        self.state["toys_delivered"] = True
        self.assertIn("toalety", get_room_tasks(self.state, "bathroom")[0][0])
        self.state["bathroom_done"] = True
        self.assertEqual([], get_room_tasks(self.state, "bathroom"))

    def test_completed_study_and_basement_objectives_disappear(self):
        self.state["basement_key"] = True
        self.assertEqual([], get_room_tasks(self.state, "study"))
        self.state["fuse_box_opened"] = True
        self.assertEqual([], get_room_tasks(self.state, "living_room"))

    def test_brother_delivery_objective_disappears(self):
        self.state["hand_item"] = "dinner_cooked"
        self.assertIn("Zanieś", get_room_tasks(self.state, "brothers_room")[0][0])
        self.state["meal_delivered"] = True
        self.assertEqual([], get_room_tasks(self.state, "brothers_room"))


if __name__ == "__main__":
    unittest.main()
