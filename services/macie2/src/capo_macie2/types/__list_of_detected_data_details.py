"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfDetectedDataDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.detected_data_details

__listOfDetectedDataDetails: TypeAlias = list[
    "capo_macie2.types.detected_data_details.DetectedDataDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfDetectedDataDetails:
    import capo_macie2.types.detected_data_details

    out: __listOfDetectedDataDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.detected_data_details._deserialize_json(item))
    return out
