"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListNotificationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.resource_arn
    import capo_wellarchitected.types.workload_id


class ListNotificationsInput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for this request.</p>"""
    resource_arn: NotRequired["capo_wellarchitected.types.resource_arn.ResourceArn"]
    """<p>The ARN for the related resource for the notification.</p> <note> <p>Only one of <code>WorkloadID</code> or <code>ResourceARN</code> should be specified.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNotificationsInput) -> dict:
    out: dict = {}
    if "workload_id" in value:
        out["WorkloadId"] = value["workload_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    return out
