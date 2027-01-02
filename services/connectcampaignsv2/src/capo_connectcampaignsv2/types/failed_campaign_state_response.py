"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#FailedCampaignStateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.get_campaign_state_batch_failure_code


class FailedCampaignStateResponse(TypedDict, closed=True):
    campaign_id: NotRequired["capo_connectcampaignsv2.types.campaign_id.CampaignId"]
    failure_code: NotRequired[
        "capo_connectcampaignsv2.types.get_campaign_state_batch_failure_code.GetCampaignStateBatchFailureCode"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedCampaignStateResponse:
    out: FailedCampaignStateResponse = {}  # type: ignore[typeddict-item]
    if data.get("campaignId") is not None:
        out["campaign_id"] = data["campaignId"]
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    return out
