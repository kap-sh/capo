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
def serialize_aws_json_1_1(value: DescribeSnapmirrorPoliciesRequest) -> dict:
    out: dict = {}
    if "snapmirror_policy_ids" in value:
        import capo_fsx.types.snapmirror_policy_ids

        out["SnapmirrorPolicyIds"] = (
            capo_fsx.types.snapmirror_policy_ids.serialize_aws_json_1_1(
                value["snapmirror_policy_ids"]
            )
        )
    if "filters" in value:
        import capo_fsx.types.snapmirror_policy_filters

        out["Filters"] = (
            capo_fsx.types.snapmirror_policy_filters.serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeSnapmirrorPoliciesRequest:
    out: DescribeSnapmirrorPoliciesRequest = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorPolicyIds") is not None:
        import capo_fsx.types.snapmirror_policy_ids

        out["snapmirror_policy_ids"] = (
            capo_fsx.types.snapmirror_policy_ids.deserialize_aws_json_1_1(
                data["SnapmirrorPolicyIds"]
            )
        )
    if data.get("Filters") is not None:
        import capo_fsx.types.snapmirror_policy_filters

        out["filters"] = (
            capo_fsx.types.snapmirror_policy_filters.deserialize_aws_json_1_1(
                data["Filters"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
