"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#UpdateSecurityPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_policy_detail


class UpdateSecurityPolicyResponse(TypedDict, closed=True):
    security_policy_detail: NotRequired[
        "capo_opensearchserverless.types.security_policy_detail.SecurityPolicyDetail"
    ]
    """<p>Details about the updated security policy.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateSecurityPolicyResponse:
    out: UpdateSecurityPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityPolicyDetail") is not None:
        import capo_opensearchserverless.types.security_policy_detail

        out["security_policy_detail"] = (
            capo_opensearchserverless.types.security_policy_detail._deserialize_aws_json_1_0(
                data["securityPolicyDetail"]
            )
        )
    return out
