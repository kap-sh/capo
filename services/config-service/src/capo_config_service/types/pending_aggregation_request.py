"""Generated from Smithy shape ``com.amazonaws.configservice#PendingAggregationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.account_id
    import capo_config_service.types.aws_region


class PendingAggregationRequest(TypedDict, closed=True):
    requester_account_id: NotRequired["capo_config_service.types.account_id.AccountId"]
    """<p>The 12-digit account ID of the account requesting to aggregate data.</p>"""
    requester_aws_region: NotRequired["capo_config_service.types.aws_region.AwsRegion"]
    """<p>The region requesting to aggregate data. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PendingAggregationRequest:
    out: PendingAggregationRequest = {}  # type: ignore[typeddict-item]
    if data.get("RequesterAccountId") is not None:
        out["requester_account_id"] = data["RequesterAccountId"]
    if data.get("RequesterAwsRegion") is not None:
        out["requester_aws_region"] = data["RequesterAwsRegion"]
    return out
