import unittest

from Equipment import Equipment
from EquipmentHashTable import EquipmentHashTable


class TestEquipmentHashTable(unittest.TestCase):
    """Tests equipment insertion, collisions, and lookup."""

    def setUp(self):
        """Creates a fresh table before each test."""
        self.table = EquipmentHashTable()

    def test_insert_and_lookup(self):
        """Verify insertion."""
        equipment = Equipment(101, "Treadmill", "Cardio area")

        self.assertTrue(self.table.insert(equipment))
        self.assertIs(self.table.lookup(101), equipment)

    def test_duplicate_id(self):
        """Check for dup IDs."""
        original = Equipment(101, "Treadmill", "Cardio area")
        duplicate = Equipment(101, "Bike", "Cardio area")

        self.table.insert(original)

        self.assertFalse(self.table.insert(duplicate))
        self.assertIs(self.table.lookup(101), original)

    def test_collision(self):
        """Check for collisions in bucket."""
        first = Equipment(101, "Treadmill", "Cardio area")
        second = Equipment(111, "Leg press", "Weight room")

        self.assertTrue(self.table.insert(first))
        self.assertTrue(self.table.insert(second))

        self.assertIs(self.table.lookup(101), first)
        self.assertIs(self.table.lookup(111), second)

    def test_missing_id(self):
        """Check for a missing ID."""
        self.table.insert(Equipment(101, "Treadmill", "Cardio area"))
        self.assertIsNone(self.table.lookup(121))

    def test_get_all_equipment_empty(self):
        """An empty table should return an empty list."""
        self.assertEqual(self.table.get_all_equipment(), [])

    def test_get_all_equipment(self):
        """Collects equipment from different and shared buckets."""
        first = Equipment(101, "Treadmill", "Cardio area")
        second = Equipment(111, "Leg press", "Weight room")
        third = Equipment(102, "Bike", "Cardio area")

        self.table.insert(first)
        self.table.insert(second)
        self.table.insert(third)

        equipment_list = self.table.get_all_equipment()

        self.assertCountEqual(
            equipment_list,
            [first, second, third]
        )


if __name__ == "__main__":
    unittest.main()