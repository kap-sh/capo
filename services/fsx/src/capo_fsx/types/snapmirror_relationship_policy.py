"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy_id
    import capo_fsx.types.snapmirror_policy_name


class SnapmirrorRelationshipPolicy(TypedDict, closed=True):
    policy_id: NotRequired["capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"]
    """<p>The ID of the SnapMirror policy.</p>"""
    policy_name: NotRequired[
        "capo_fsx.types.snapmirror_policy_name.SnapmirrorPolicyName"
    ]
    """<p>The name of the SnapMirror policy in ONTAP.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorRelationshipPolicy) -> dict:
    out: dict = {}
    if "policy_id" in value:
        out["PolicyId"] = value["policy_id"]
    if "policy_name" in value:
        out["PolicyName"] = value["policy_name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorRelationshipPolicy:
    out: SnapmirrorRelationshipPolicy = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    return out
