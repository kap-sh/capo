"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#GetSecurityPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.policy_name
    import capo_opensearchserverless.types.security_policy_type


class GetSecurityPolicyRequest(TypedDict, closed=True):
    type: "capo_opensearchserverless.types.security_policy_type.SecurityPolicyType"
    """<p>The type of security policy.</p>"""
    name: "capo_opensearchserverless.types.policy_name.PolicyName"
    """<p>The name of the security policy.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetSecurityPolicyRequest) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    out["name"] = value["name"]
    return out
