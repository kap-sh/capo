"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfJourneyRunResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_run_response

ListOfJourneyRunResponse: TypeAlias = list[
    "capo_pinpoint.types.journey_run_response.JourneyRunResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfJourneyRunResponse:
    import capo_pinpoint.types.journey_run_response

    out: ListOfJourneyRunResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.journey_run_response._deserialize_json(item))
    return out
