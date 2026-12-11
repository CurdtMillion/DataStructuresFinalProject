import unittest

from Equipment import Equipment
from EquipmentSorter import insertion_sort


class TestEquipmentSorter(unittest.TestCase):
    """Tests sorting equipment by ID."""

    def test_unsorted_equipment(self):
        first = Equipment(111, "Leg press", "Weight room")
        second = Equipment(101, "Treadmill", "Cardio area")
        third = Equipment(121, "Bike", "Cardio area")
        equipment_list = [first, second, third]

        insertion_sort(equipment_list)

        # Check order and confirm the original objects are preserved.
        self.assertEqual(equipment_list, [second, first, third])

    def test_already_sorted(self):
        first = Equipment(101, "Treadmill", "Cardio area")
        second = Equipment(111, "Leg press", "Weight room")
        equipment_list = [first, second]

        insertion_sort(equipment_list)

        self.assertEqual(equipment_list, [first, second])

    def test_empty_list(self):
        equipment_list = []

        insertion_sort(equipment_list)

        self.assertEqual(equipment_list, [])

    def test_single_equipment(self):
        equipment = Equipment(101, "Treadmill", "Cardio area")
        equipment_list = [equipment]

        insertion_sort(equipment_list)

        self.assertEqual(equipment_list, [equipment])


if __name__ == "__main__":
    unittest.main()