"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListUltraServersByReservedCapacityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.reserved_capacity_arn


class ListUltraServersByReservedCapacityRequest(TypedDict, closed=True):
    reserved_capacity_arn: NotRequired[
        "capo_sagemaker.types.reserved_capacity_arn.ReservedCapacityArn"
    ]
    """<p>The ARN of the reserved capacity to list UltraServers for.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of UltraServers to return in the response. The default value is 10.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListUltraServersByReservedCapacityRequest) -> dict:
    out: dict = {}
    if "reserved_capacity_arn" in value:
        out["ReservedCapacityArn"] = value["reserved_capacity_arn"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
