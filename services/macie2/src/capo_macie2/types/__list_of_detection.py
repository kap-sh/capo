"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfDetection``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.detection

__listOfDetection: TypeAlias = list["capo_macie2.types.detection.Detection"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfDetection:
    import capo_macie2.types.detection

    out: __listOfDetection = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.detection.deserialize_json(item))
    return out
