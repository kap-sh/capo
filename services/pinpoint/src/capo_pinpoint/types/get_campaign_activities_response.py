"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetCampaignActivitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.activities_response


class GetCampaignActivitiesResponse(TypedDict, closed=True):
    activities_response: NotRequired[
        "capo_pinpoint.types.activities_response.ActivitiesResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCampaignActivitiesResponse:
    out: GetCampaignActivitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ActivitiesResponse") is not None:
        import capo_pinpoint.types.activities_response

        out["activities_response"] = (
            capo_pinpoint.types.activities_response._deserialize_json(
                data["ActivitiesResponse"]
            )
        )
    return out
