"""Generated from Smithy shape ``com.amazonaws.glue#PutResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string


class PutResourcePolicyResponse(TypedDict, closed=True):
    policy_hash: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>A hash of the policy that has just been set. This must be included in a subsequent call that overwrites or updates this policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutResourcePolicyResponse:
    out: PutResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyHash") is not None:
        out["policy_hash"] = data["PolicyHash"]
    return out
