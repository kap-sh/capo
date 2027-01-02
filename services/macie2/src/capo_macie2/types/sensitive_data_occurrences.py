"""Generated from Smithy shape ``com.amazonaws.macie2#SensitiveDataOccurrences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_detected_data_details
    import capo_macie2.types.__string

SensitiveDataOccurrences: TypeAlias = dict[
    "capo_macie2.types.__string.__string",
    "capo_macie2.types.__list_of_detected_data_details.__listOfDetectedDataDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SensitiveDataOccurrences:
    out: SensitiveDataOccurrences = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_macie2.types.__list_of_detected_data_details

        out[key] = capo_macie2.types.__list_of_detected_data_details._deserialize_json(
            value
        )
    return out
