"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfUnavailabilityReasonCode``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.unavailability_reason_code

__listOfUnavailabilityReasonCode: TypeAlias = list[
    "capo_macie2.types.unavailability_reason_code.UnavailabilityReasonCode"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfUnavailabilityReasonCode:
    import capo_macie2.types.unavailability_reason_code

    out: __listOfUnavailabilityReasonCode = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.unavailability_reason_code._deserialize_json(item))
    return out
