"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetCampaignVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.campaigns_response


class GetCampaignVersionsResponse(TypedDict, closed=True):
    campaigns_response: NotRequired[
        "capo_pinpoint.types.campaigns_response.CampaignsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCampaignVersionsResponse:
    out: GetCampaignVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CampaignsResponse") is not None:
        import capo_pinpoint.types.campaigns_response

        out["campaigns_response"] = (
            capo_pinpoint.types.campaigns_response._deserialize_json(
                data["CampaignsResponse"]
            )
        )
    return out
