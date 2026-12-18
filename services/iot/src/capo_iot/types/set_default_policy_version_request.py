"""Generated from Smithy shape ``com.amazonaws.iot#SetDefaultPolicyVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.policy_name
    import capo_iot.types.policy_version_id


class SetDefaultPolicyVersionRequest(TypedDict, closed=True):
    policy_name: "capo_iot.types.policy_name.PolicyName"
    """<p>The policy name.</p>"""
    policy_version_id: "capo_iot.types.policy_version_id.PolicyVersionId"
    """<p>The policy version ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SetDefaultPolicyVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> SetDefaultPolicyVersionRequest:
    out: SetDefaultPolicyVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    else:
        out["policy_name"] = ""
    if data.get("policyVersionId") is not None:
        out["policy_version_id"] = data["policyVersionId"]
    else:
        out["policy_version_id"] = ""
    return out
