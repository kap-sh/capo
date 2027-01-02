"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeSnapshotPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token
    import capo_fsx.types.snapshot_policy_filters
    import capo_fsx.types.snapshot_policy_ids


class DescribeSnapshotPoliciesRequest(TypedDict, closed=True):
    snapshot_policy_ids: NotRequired[
        "capo_fsx.types.snapshot_policy_ids.SnapshotPolicyIds"
    ]
    """<p>The IDs of the snapshot policies that you want to retrieve. If you also specify <code>Filters</code>, only snapshot policies that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a <code>SnapshotPolicyNotFound</code> error occurs.</p>"""
    filters: NotRequired["capo_fsx.types.snapshot_policy_filters.SnapshotPolicyFilters"]
    """<p>The filters structure. The supported names are <code>file-system-id</code> or <code>storage-virtual-machine-id</code>.</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeSnapshotPoliciesRequest) -> dict:
    out: dict = {}
    if "snapshot_policy_ids" in value:
        import capo_fsx.types.snapshot_policy_ids

        out["SnapshotPolicyIds"] = (
            capo_fsx.types.snapshot_policy_ids._serialize_aws_json_1_1(
                value["snapshot_policy_ids"]
            )
        )
    if "filters" in value:
        import capo_fsx.types.snapshot_policy_filters

        out["Filters"] = capo_fsx.types.snapshot_policy_filters._serialize_aws_json_1_1(
            value["filters"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
