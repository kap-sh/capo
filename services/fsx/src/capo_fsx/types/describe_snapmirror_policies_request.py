"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeSnapmirrorPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token
    import capo_fsx.types.snapmirror_policy_filters
    import capo_fsx.types.snapmirror_policy_ids


class DescribeSnapmirrorPoliciesRequest(TypedDict, closed=True):
    snapmirror_policy_ids: NotRequired[
        "capo_fsx.types.snapmirror_policy_ids.SnapmirrorPolicyIds"
    ]
    """<p>The IDs of the SnapMirror policies that you want to retrieve. If you also specify <code>Filters</code>, only SnapMirror policies that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a <code>SnapmirrorPolicyNotFound</code> error occurs.</p>"""
    filters: NotRequired[
        "capo_fsx.types.snapmirror_policy_filters.SnapmirrorPolicyFilters"
    ]
    """<p>The filters structure. The supported names are <code>file-system-id</code> or <code>storage-virtual-machine-id</code>.</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeSnapmirrorPoliciesRequest) -> dict:
    out: dict = {}
    if "snapmirror_policy_ids" in value:
        import capo_fsx.types.snapmirror_policy_ids

        out["SnapmirrorPolicyIds"] = (
            capo_fsx.types.snapmirror_policy_ids._serialize_aws_json_1_1(
                value["snapmirror_policy_ids"]
            )
        )
    if "filters" in value:
        import capo_fsx.types.snapmirror_policy_filters

        out["Filters"] = (
            capo_fsx.types.snapmirror_policy_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
