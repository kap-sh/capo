"""Generated from Smithy shape ``com.amazonaws.wafv2#GetPermissionPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.policy_string


class GetPermissionPolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_wafv2.types.policy_string.PolicyString"]
    """<p>The IAM policy that is attached to the specified rule group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPermissionPolicyResponse:
    out: GetPermissionPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
