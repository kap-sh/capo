"""Generated from Smithy shape ``com.amazonaws.rekognition#EquipmentDetections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.equipment_detection

EquipmentDetections: TypeAlias = list[
    "capo_rekognition.types.equipment_detection.EquipmentDetection"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EquipmentDetections:
    import capo_rekognition.types.equipment_detection

    out: EquipmentDetections = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.equipment_detection._deserialize_aws_json_1_1(item)
        )
    return out
