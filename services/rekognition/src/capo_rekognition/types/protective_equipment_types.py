"""Generated from Smithy shape ``com.amazonaws.rekognition#ProtectiveEquipmentTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.protective_equipment_type

ProtectiveEquipmentTypes: TypeAlias = list[
    "capo_rekognition.types.protective_equipment_type.ProtectiveEquipmentType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProtectiveEquipmentTypes) -> list:
    import capo_rekognition.types.protective_equipment_type

    out: list = []
    for item in value:
        out.append(
            capo_rekognition.types.protective_equipment_type._serialize_aws_json_1_1(
                item
            )
        )
    return out
