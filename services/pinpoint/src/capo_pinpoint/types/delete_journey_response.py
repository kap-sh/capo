"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteJourneyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_response


class DeleteJourneyResponse(TypedDict, closed=True):
    journey_response: NotRequired[
        "capo_pinpoint.types.journey_response.JourneyResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteJourneyResponse:
    out: DeleteJourneyResponse = {}  # type: ignore[typeddict-item]
    if data.get("JourneyResponse") is not None:
        import capo_pinpoint.types.journey_response

        out["journey_response"] = (
            capo_pinpoint.types.journey_response._deserialize_json(
                data["JourneyResponse"]
            )
        )
    return out
