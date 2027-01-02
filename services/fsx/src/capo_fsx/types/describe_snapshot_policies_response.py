"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeSnapshotPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.next_token
    import capo_fsx.types.snapshot_policies


class DescribeSnapshotPoliciesResponse(TypedDict, closed=True):
    snapshot_policies: NotRequired["capo_fsx.types.snapshot_policies.SnapshotPolicies"]
    """<p>Describes each snapshot policy returned by the <code>DescribeSnapshotPolicies</code> operation.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSnapshotPoliciesResponse:
    out: DescribeSnapshotPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotPolicies") is not None:
        import capo_fsx.types.snapshot_policies

        out["snapshot_policies"] = (
            capo_fsx.types.snapshot_policies._deserialize_aws_json_1_1(
                data["SnapshotPolicies"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
