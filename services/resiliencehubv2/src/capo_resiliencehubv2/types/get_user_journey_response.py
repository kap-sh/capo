"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetUserJourneyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.user_journey


class GetUserJourneyResponse(TypedDict, closed=True):
    user_journey: "capo_resiliencehubv2.types.user_journey.UserJourney"
    """<p>The requested user journey.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUserJourneyResponse:
    out: GetUserJourneyResponse = {}  # type: ignore[typeddict-item]
    if data.get("userJourney") is not None:
        import capo_resiliencehubv2.types.user_journey

        out["user_journey"] = capo_resiliencehubv2.types.user_journey._deserialize_json(
            data["userJourney"]
        )
    else:
        raise DeserializationError("GetUserJourneyResponse.user_journey required")
    return out
