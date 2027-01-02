"""Generated from Smithy shape ``com.amazonaws.rekognition#ProtectiveEquipmentPersons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.protective_equipment_person

ProtectiveEquipmentPersons: TypeAlias = list[
    "capo_rekognition.types.protective_equipment_person.ProtectiveEquipmentPerson"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProtectiveEquipmentPersons:
    import capo_rekognition.types.protective_equipment_person

    out: ProtectiveEquipmentPersons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.protective_equipment_person._deserialize_aws_json_1_1(
                item
            )
        )
    return out
