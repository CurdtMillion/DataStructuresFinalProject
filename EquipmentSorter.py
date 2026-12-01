def insertion_sort(equipment_list):
    """Sorts equipment by ID in ascending order."""
    for i in range(1, len(equipment_list)):
        current_equipment = equipment_list[i]
        j = i - 1

        while (
            j >= 0
            and equipment_list[j].equipment_id
            > current_equipment.equipment_id
        ):
            equipment_list[j + 1] = equipment_list[j]
            j -= 1

        equipment_list[j + 1] = current_equipment

    return equipment_list
