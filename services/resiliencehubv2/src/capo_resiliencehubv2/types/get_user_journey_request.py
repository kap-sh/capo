"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetUserJourneyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.user_journey_id


class GetUserJourneyRequest(TypedDict, closed=True):
    system_arn: "capo_resiliencehubv2.types.arn.Arn"
    user_journey_id: "capo_resiliencehubv2.types.user_journey_id.UserJourneyId"
    """<p>The identifier of the user journey to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetUserJourneyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetUserJourneyRequest:
    out: GetUserJourneyRequest = {}  # type: ignore[typeddict-item]
    if data.get("systemArn") is not None:
        out["system_arn"] = data["systemArn"]
    else:
        out["system_arn"] = ""
    if data.get("userJourneyId") is not None:
        out["user_journey_id"] = data["userJourneyId"]
    else:
        out["user_journey_id"] = ""
    return out
