"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#GetCampaignStateBatchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.failed_campaign_state_response_list
    import capo_connectcampaignsv2.types.successful_campaign_state_response_list


class GetCampaignStateBatchResponse(TypedDict, closed=True):
    successful_requests: NotRequired[
        "capo_connectcampaignsv2.types.successful_campaign_state_response_list.SuccessfulCampaignStateResponseList"
    ]
    failed_requests: NotRequired[
        "capo_connectcampaignsv2.types.failed_campaign_state_response_list.FailedCampaignStateResponseList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCampaignStateBatchResponse:
    out: GetCampaignStateBatchResponse = {}  # type: ignore[typeddict-item]
    if data.get("successfulRequests") is not None:
        import capo_connectcampaignsv2.types.successful_campaign_state_response_list

        out["successful_requests"] = (
            capo_connectcampaignsv2.types.successful_campaign_state_response_list._deserialize_json(
                data["successfulRequests"]
            )
        )
    if data.get("failedRequests") is not None:
        import capo_connectcampaignsv2.types.failed_campaign_state_response_list

        out["failed_requests"] = (
            capo_connectcampaignsv2.types.failed_campaign_state_response_list._deserialize_json(
                data["failedRequests"]
            )
        )
    return out
