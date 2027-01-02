"""Generated from Smithy shape ``com.amazonaws.securityhub#CustomDataIdentifiersDetectionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.custom_data_identifiers_detections

CustomDataIdentifiersDetectionsList: TypeAlias = list[
    "capo_securityhub.types.custom_data_identifiers_detections.CustomDataIdentifiersDetections"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomDataIdentifiersDetectionsList) -> list:
    import capo_securityhub.types.custom_data_identifiers_detections

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.custom_data_identifiers_detections._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> CustomDataIdentifiersDetectionsList:
    import capo_securityhub.types.custom_data_identifiers_detections

    out: CustomDataIdentifiersDetectionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.custom_data_identifiers_detections._deserialize_json(
                item
            )
        )
    return out
