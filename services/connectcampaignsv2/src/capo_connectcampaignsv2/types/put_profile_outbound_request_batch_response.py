"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#PutProfileOutboundRequestBatchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.failed_profile_outbound_request_list
    import capo_connectcampaignsv2.types.successful_profile_outbound_request_list


class PutProfileOutboundRequestBatchResponse(TypedDict, closed=True):
    successful_requests: NotRequired[
        "capo_connectcampaignsv2.types.successful_profile_outbound_request_list.SuccessfulProfileOutboundRequestList"
    ]
    failed_requests: NotRequired[
        "capo_connectcampaignsv2.types.failed_profile_outbound_request_list.FailedProfileOutboundRequestList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutProfileOutboundRequestBatchResponse:
    out: PutProfileOutboundRequestBatchResponse = {}  # type: ignore[typeddict-item]
    if data.get("successfulRequests") is not None:
        import capo_connectcampaignsv2.types.successful_profile_outbound_request_list

        out["successful_requests"] = (
            capo_connectcampaignsv2.types.successful_profile_outbound_request_list._deserialize_json(
                data["successfulRequests"]
            )
        )
    if data.get("failedRequests") is not None:
        import capo_connectcampaignsv2.types.failed_profile_outbound_request_list

        out["failed_requests"] = (
            capo_connectcampaignsv2.types.failed_profile_outbound_request_list._deserialize_json(
                data["failedRequests"]
            )
        )
    return out
