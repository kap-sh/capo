"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteCampaignResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.campaign_response


class DeleteCampaignResponse(TypedDict, closed=True):
    campaign_response: NotRequired[
        "capo_pinpoint.types.campaign_response.CampaignResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteCampaignResponse:
    out: DeleteCampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("CampaignResponse") is not None:
        import capo_pinpoint.types.campaign_response

        out["campaign_response"] = (
            capo_pinpoint.types.campaign_response._deserialize_json(
                data["CampaignResponse"]
            )
        )
    return out
