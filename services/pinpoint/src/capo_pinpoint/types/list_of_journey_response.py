"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfJourneyResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_response

ListOfJourneyResponse: TypeAlias = list[
    "capo_pinpoint.types.journey_response.JourneyResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfJourneyResponse:
    import capo_pinpoint.types.journey_response

    out: ListOfJourneyResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.journey_response._deserialize_json(item))
    return out
