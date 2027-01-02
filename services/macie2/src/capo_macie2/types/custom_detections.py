"""Generated from Smithy shape ``com.amazonaws.macie2#CustomDetections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.custom_detection

CustomDetections: TypeAlias = list["capo_macie2.types.custom_detection.CustomDetection"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomDetections:
    import capo_macie2.types.custom_detection

    out: CustomDetections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.custom_detection._deserialize_json(item))
    return out
