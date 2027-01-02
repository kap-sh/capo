"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeStackResourceDriftsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.boxed_max_results
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.stack_name_or_id
    import capo_cloudformation.types.stack_resource_drift_status_filters


class DescribeStackResourceDriftsInput(TypedDict, closed=True):
    stack_name: NotRequired["capo_cloudformation.types.stack_name_or_id.StackNameOrId"]
    """<p>The name of the stack for which you want drift information.</p>"""
    stack_resource_drift_status_filters: NotRequired[
        "capo_cloudformation.types.stack_resource_drift_status_filters.StackResourceDriftStatusFilters"
    ]
    """<p>The resource drift status values to use as filters for the resource drift results returned.</p> <ul> <li> <p> <code>DELETED</code>: The resource differs from its expected template configuration in that the resource has been deleted.</p> </li> <li> <p> <code>MODIFIED</code>: One or more resource properties differ from their expected template values.</p> </li> <li> <p> <code>IN_SYNC</code>: The resource's actual configuration matches its expected template configuration.</p> </li> <li> <p> <code>NOT_CHECKED</code>: CloudFormation doesn't currently return this value.</p> </li> <li> <p> <code>UNKNOWN</code>: CloudFormation could not run drift detection for the resource.</p> </li> </ul>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_results: NotRequired[
        "capo_cloudformation.types.boxed_max_results.BoxedMaxResults"
    ]
    """<p>The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can assign to the <code>NextToken</code> request parameter to get the next set of results.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeStackResourceDriftsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "stack_name" in value:
        pairs.append((f"{key_prefix}StackName", str(value["stack_name"])))
    if "stack_resource_drift_status_filters" in value:
        import capo_cloudformation.types.stack_resource_drift_status_filters

        capo_cloudformation.types.stack_resource_drift_status_filters._serialize_query(
            value["stack_resource_drift_status_filters"],
            pairs,
            f"{key_prefix}StackResourceDriftStatusFilters",
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
