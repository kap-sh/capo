"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateUserJourneyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.user_journey


class CreateUserJourneyResponse(TypedDict, closed=True):
    user_journey: "capo_resiliencehubv2.types.user_journey.UserJourney"
    """<p>The created user journey.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateUserJourneyResponse:
    out: CreateUserJourneyResponse = {}  # type: ignore[typeddict-item]
    if data.get("userJourney") is not None:
        import capo_resiliencehubv2.types.user_journey

        out["user_journey"] = capo_resiliencehubv2.types.user_journey._deserialize_json(
            data["userJourney"]
        )
    else:
        raise DeserializationError("CreateUserJourneyResponse.user_journey required")
    return out
