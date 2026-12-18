"""Generated from Smithy shape ``com.amazonaws.iot#AttachPrincipalPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.policy_name
    import capo_iot.types.principal


class AttachPrincipalPolicyRequest(TypedDict, closed=True):
    policy_name: "capo_iot.types.policy_name.PolicyName"
    """<p>The policy name.</p>"""
    principal: "capo_iot.types.principal.Principal"
    """<p>The principal, which can be a certificate ARN (as returned from the CreateCertificate operation) or an Amazon Cognito ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AttachPrincipalPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> AttachPrincipalPolicyRequest:
    out: AttachPrincipalPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    else:
        out["policy_name"] = ""
    return out
