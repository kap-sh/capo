"""Generated from Smithy shape ``com.amazonaws.iot#PolicyVersionIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.policy_name
    import capo_iot.types.policy_version_id


class PolicyVersionIdentifier(TypedDict, closed=True):
    policy_name: NotRequired["capo_iot.types.policy_name.PolicyName"]
    """<p>The name of the policy.</p>"""
    policy_version_id: NotRequired["capo_iot.types.policy_version_id.PolicyVersionId"]
    """<p>The ID of the version of the policy associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyVersionIdentifier) -> dict:
    out: dict = {}
    if "policy_name" in value:
        out["policyName"] = value["policy_name"]
    if "policy_version_id" in value:
        out["policyVersionId"] = value["policy_version_id"]
    return out


def _deserialize_json(data: dict) -> PolicyVersionIdentifier:
    out: PolicyVersionIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    if data.get("policyVersionId") is not None:
        out["policy_version_id"] = data["policyVersionId"]
    return out
