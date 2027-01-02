"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListStackInstanceResourceDriftsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.account
    import capo_cloudformation.types.call_as
    import capo_cloudformation.types.client_request_token
    import capo_cloudformation.types.max_results
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.region
    import capo_cloudformation.types.stack_resource_drift_status_filters
    import capo_cloudformation.types.stack_set_name_or_id


class ListStackInstanceResourceDriftsInput(TypedDict, closed=True):
    stack_set_name: NotRequired[
        "capo_cloudformation.types.stack_set_name_or_id.StackSetNameOrId"
    ]
    """<p>The name or unique ID of the StackSet that you want to list drifted resources for.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_results: NotRequired["capo_cloudformation.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can assign to the <code>NextToken</code> request parameter to get the next set of results.</p>"""
    stack_instance_resource_drift_statuses: NotRequired[
        "capo_cloudformation.types.stack_resource_drift_status_filters.StackResourceDriftStatusFilters"
    ]
    """<p>The resource drift status of the stack instance. </p> <ul> <li> <p> <code>DELETED</code>: The resource differs from its expected template configuration in that the resource has been deleted.</p> </li> <li> <p> <code>MODIFIED</code>: One or more resource properties differ from their expected template values.</p> </li> <li> <p> <code>IN_SYNC</code>: The resource's actual configuration matches its expected template configuration.</p> </li> <li> <p> <code>NOT_CHECKED</code>: CloudFormation doesn't currently return this value.</p> </li> </ul>"""
    stack_instance_account: NotRequired["capo_cloudformation.types.account.Account"]
    """<p>The name of the Amazon Web Services account that you want to list resource drifts for.</p>"""
    stack_instance_region: NotRequired["capo_cloudformation.types.region.Region"]
    """<p>The name of the Region where you want to list resource drifts.</p>"""
    operation_id: NotRequired[
        "capo_cloudformation.types.client_request_token.ClientRequestToken"
    ]
    """<p>The unique ID of the drift operation.</p>"""
    call_as: NotRequired["capo_cloudformation.types.call_as.CallAs"]
    """<p>[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.</p> <p>By default, <code>SELF</code> is specified. Use <code>SELF</code> for StackSets with self-managed permissions.</p> <ul> <li> <p>If you are signed in to the management account, specify <code>SELF</code>.</p> </li> <li> <p>If you are signed in to a delegated administrator account, specify <code>DELEGATED_ADMIN</code>.</p> <p>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see <a href="https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html">Register a delegated administrator</a> in the <i>CloudFormation User Guide</i>.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListStackInstanceResourceDriftsInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "stack_set_name" in value:
        pairs.append((f"{key_prefix}StackSetName", str(value["stack_set_name"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "stack_instance_resource_drift_statuses" in value:
        import capo_cloudformation.types.stack_resource_drift_status_filters

        capo_cloudformation.types.stack_resource_drift_status_filters._serialize_query(
            value["stack_instance_resource_drift_statuses"],
            pairs,
            f"{key_prefix}StackInstanceResourceDriftStatuses",
        )
    if "stack_instance_account" in value:
        pairs.append(
            (f"{key_prefix}StackInstanceAccount", str(value["stack_instance_account"]))
        )
    if "stack_instance_region" in value:
        pairs.append(
            (f"{key_prefix}StackInstanceRegion", str(value["stack_instance_region"]))
        )
    if "operation_id" in value:
        pairs.append((f"{key_prefix}OperationId", str(value["operation_id"])))
    if "call_as" in value:
        import capo_cloudformation.types.call_as

        capo_cloudformation.types.call_as._serialize_query(
            value["call_as"], pairs, f"{key_prefix}CallAs"
        )
