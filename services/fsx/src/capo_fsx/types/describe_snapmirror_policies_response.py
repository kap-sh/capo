"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeSnapmirrorPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.next_token
    import capo_fsx.types.snapmirror_policies


class DescribeSnapmirrorPoliciesResponse(TypedDict, closed=True):
    snapmirror_policies: NotRequired[
        "capo_fsx.types.snapmirror_policies.SnapmirrorPolicies"
    ]
    """<p>Describes each SnapMirror policy returned by the <code>DescribeSnapmirrorPolicies</code> operation.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeSnapmirrorPoliciesResponse) -> dict:
    out: dict = {}
    if "snapmirror_policies" in value:
        import capo_fsx.types.snapmirror_policies

        out["SnapmirrorPolicies"] = (
            capo_fsx.types.snapmirror_policies.serialize_aws_json_1_1(
                value["snapmirror_policies"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeSnapmirrorPoliciesResponse:
    out: DescribeSnapmirrorPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorPolicies") is not None:
        import capo_fsx.types.snapmirror_policies

        out["snapmirror_policies"] = (
            capo_fsx.types.snapmirror_policies.deserialize_aws_json_1_1(
                data["SnapmirrorPolicies"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
