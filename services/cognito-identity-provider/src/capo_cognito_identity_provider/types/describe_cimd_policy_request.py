"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DescribeCIMDPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cimd_policy_id_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class DescribeCIMDPolicyRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that contains the CIMD policy.</p>"""
    cimd_policy_id: (
        "capo_cognito_identity_provider.types.cimd_policy_id_type.CIMDPolicyIdType"
    )
    """<p>The ID of the CIMD policy that you want to describe.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeCIMDPolicyRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["CIMDPolicyId"] = value["cimd_policy_id"]
    return out
