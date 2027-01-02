"""Generated from Smithy shape ``com.amazonaws.mpa#GetResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.policy_type
    import capo_mpa.types.string


class GetResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_mpa.types.string.String"
    """<p>Amazon Resource Name (ARN) for the resource.</p>"""
    policy_name: "capo_mpa.types.string.String"
    """<p>Name of the policy.</p>"""
    policy_type: "capo_mpa.types.policy_type.PolicyType"
    """<p>The type of policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourcePolicyRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    out["PolicyName"] = value["policy_name"]
    import capo_mpa.types.policy_type

    out["PolicyType"] = capo_mpa.types.policy_type._serialize_json(value["policy_type"])
    return out
