import unittest

from Equipment import Equipment
from EquipmentHashTable import EquipmentHashTable
from RepairRequest import RepairRequest
from RepairQueue import RepairQueue


class TestRepairWorkflow(unittest.TestCase):
    """Tests equipment lookup and repair work together."""

    def test_complete_repairs_in_order(self):
        equipment_table = EquipmentHashTable()
        repair_queue = RepairQueue()

        treadmill = Equipment(101, "Treadmill", "Cardio area")
        leg_press = Equipment(111, "Leg press", "Weight room")

        equipment_table.insert(treadmill)
        equipment_table.insert(leg_press)

        first_request = RepairRequest(101, "Belt slips")
        second_request = RepairRequest(111, "Seat is loose")

        repair_queue.enqueue(first_request)
        repair_queue.enqueue(second_request)

        completed = repair_queue.dequeue()

        self.assertIs(completed, first_request)
        self.assertIs(
            equipment_table.lookup(completed.equipment_id),
            treadmill
        )

        completed = repair_queue.dequeue()

        self.assertIs(completed, second_request)
        self.assertIs(
            equipment_table.lookup(completed.equipment_id),
            leg_press
        )

        self.assertIsNone(repair_queue.dequeue())

        self.assertIs(equipment_table.lookup(101), treadmill)
        self.assertIs(equipment_table.lookup(111), leg_press)


if __name__ == "__main__":
    unittest.main()