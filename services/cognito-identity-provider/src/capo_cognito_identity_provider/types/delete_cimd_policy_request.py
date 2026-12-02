"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DeleteCIMDPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cimd_policy_id_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class DeleteCIMDPolicyRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that contains the CIMD policy.</p>"""
    cimd_policy_id: (
        "capo_cognito_identity_provider.types.cimd_policy_id_type.CIMDPolicyIdType"
    )
    """<p>The ID of the CIMD policy that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteCIMDPolicyRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["CIMDPolicyId"] = value["cimd_policy_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteCIMDPolicyRequest:
    out: DeleteCIMDPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("UserPoolId") is not None:
        out["user_pool_id"] = data["UserPoolId"]
    else:
        out["user_pool_id"] = ""
    if data.get("CIMDPolicyId") is not None:
        out["cimd_policy_id"] = data["CIMDPolicyId"]
    else:
        out["cimd_policy_id"] = ""
    return out
