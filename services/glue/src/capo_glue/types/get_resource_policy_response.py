"""Generated from Smithy shape ``com.amazonaws.glue#GetResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string
    import capo_glue.types.policy_json_string
    import capo_glue.types.timestamp


class GetResourcePolicyResponse(TypedDict, closed=True):
    policy_in_json: NotRequired["capo_glue.types.policy_json_string.PolicyJsonString"]
    """<p>Contains the requested policy document, in JSON format.</p>"""
    policy_hash: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>Contains the hash value associated with this policy.</p>"""
    create_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time at which the policy was created.</p>"""
    update_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time at which the policy was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResourcePolicyResponse:
    out: GetResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyInJson") is not None:
        out["policy_in_json"] = data["PolicyInJson"]
    if data.get("PolicyHash") is not None:
        out["policy_hash"] = data["PolicyHash"]
    if data.get("CreateTime") is not None:
        import capo_glue.types.timestamp

        out["create_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CreateTime"]
        )
    if data.get("UpdateTime") is not None:
        import capo_glue.types.timestamp

        out["update_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["UpdateTime"]
        )
    return out
