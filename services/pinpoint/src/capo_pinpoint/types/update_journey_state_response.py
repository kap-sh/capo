"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateJourneyStateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_response


class UpdateJourneyStateResponse(TypedDict, closed=True):
    journey_response: NotRequired[
        "capo_pinpoint.types.journey_response.JourneyResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateJourneyStateResponse:
    out: UpdateJourneyStateResponse = {}  # type: ignore[typeddict-item]
    if data.get("JourneyResponse") is not None:
        import capo_pinpoint.types.journey_response

        out["journey_response"] = (
            capo_pinpoint.types.journey_response._deserialize_json(
                data["JourneyResponse"]
            )
        )
    return out
