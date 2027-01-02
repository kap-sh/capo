"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfSuppressDataIdentifier``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.suppress_data_identifier

__listOfSuppressDataIdentifier: TypeAlias = list[
    "capo_macie2.types.suppress_data_identifier.SuppressDataIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfSuppressDataIdentifier) -> list:
    import capo_macie2.types.suppress_data_identifier

    out: list = []
    for item in value:
        out.append(capo_macie2.types.suppress_data_identifier._serialize_json(item))
    return out
