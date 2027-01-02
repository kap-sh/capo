"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#PutDialRequestBatchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.failed_request_list
    import capo_connectcampaigns.types.successful_request_list


class PutDialRequestBatchResponse(TypedDict, closed=True):
    successful_requests: NotRequired[
        "capo_connectcampaigns.types.successful_request_list.SuccessfulRequestList"
    ]
    failed_requests: NotRequired[
        "capo_connectcampaigns.types.failed_request_list.FailedRequestList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutDialRequestBatchResponse:
    out: PutDialRequestBatchResponse = {}  # type: ignore[typeddict-item]
    if data.get("successfulRequests") is not None:
        import capo_connectcampaigns.types.successful_request_list

        out["successful_requests"] = (
            capo_connectcampaigns.types.successful_request_list._deserialize_json(
                data["successfulRequests"]
            )
        )
    if data.get("failedRequests") is not None:
        import capo_connectcampaigns.types.failed_request_list

        out["failed_requests"] = (
            capo_connectcampaigns.types.failed_request_list._deserialize_json(
                data["failedRequests"]
            )
        )
    return out
