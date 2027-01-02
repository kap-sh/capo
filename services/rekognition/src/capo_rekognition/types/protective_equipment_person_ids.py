"""Generated from Smithy shape ``com.amazonaws.rekognition#ProtectiveEquipmentPersonIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.u_integer

ProtectiveEquipmentPersonIds: TypeAlias = list[
    "capo_rekognition.types.u_integer.UInteger"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProtectiveEquipmentPersonIds:
    return [item for item in data if item is not None]
