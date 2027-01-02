"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.policy
    import capo_lookoutequipment.types.policy_revision_id
    import capo_lookoutequipment.types.timestamp


class DescribeResourcePolicyResponse(TypedDict, closed=True):
    policy_revision_id: NotRequired[
        "capo_lookoutequipment.types.policy_revision_id.PolicyRevisionId"
    ]
    """<p>A unique identifier for a revision of the resource policy.</p>"""
    resource_policy: NotRequired["capo_lookoutequipment.types.policy.Policy"]
    """<p>The resource policy in a JSON-formatted string.</p>"""
    creation_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>The time when the resource policy was created.</p>"""
    last_modified_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>The time when the resource policy was last modified.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeResourcePolicyResponse:
    out: DescribeResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyRevisionId") is not None:
        out["policy_revision_id"] = data["PolicyRevisionId"]
    if data.get("ResourcePolicy") is not None:
        out["resource_policy"] = data["ResourcePolicy"]
    if data.get("CreationTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["creation_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["last_modified_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["LastModifiedTime"]
            )
        )
    return out
