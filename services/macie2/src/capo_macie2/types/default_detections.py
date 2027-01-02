"""Generated from Smithy shape ``com.amazonaws.macie2#DefaultDetections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.default_detection

DefaultDetections: TypeAlias = list[
    "capo_macie2.types.default_detection.DefaultDetection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DefaultDetections:
    import capo_macie2.types.default_detection

    out: DefaultDetections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.default_detection._deserialize_json(item))
    return out
