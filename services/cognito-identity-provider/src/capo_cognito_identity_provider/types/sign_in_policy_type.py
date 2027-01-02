"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#SignInPolicyType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.allowed_first_auth_factors_list_type


class SignInPolicyType(TypedDict, closed=True):
    allowed_first_auth_factors: NotRequired[
        "capo_cognito_identity_provider.types.allowed_first_auth_factors_list_type.AllowedFirstAuthFactorsListType"
    ]
    """<p>The sign-in methods that a user pool supports as the first factor. You can permit users to start authentication with a standard username and password, or with other one-time password and hardware factors.</p> <note> <p> <code>SOFTWARE_TOKEN</code> is not currently supported as a first auth factor. Do not include this value in <code>AllowedFirstAuthFactors</code>.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SignInPolicyType) -> dict:
    out: dict = {}
    if "allowed_first_auth_factors" in value:
        import capo_cognito_identity_provider.types.allowed_first_auth_factors_list_type

        out["AllowedFirstAuthFactors"] = (
            capo_cognito_identity_provider.types.allowed_first_auth_factors_list_type._serialize_aws_json_1_1(
                value["allowed_first_auth_factors"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SignInPolicyType:
    out: SignInPolicyType = {}  # type: ignore[typeddict-item]
    if data.get("AllowedFirstAuthFactors") is not None:
        import capo_cognito_identity_provider.types.allowed_first_auth_factors_list_type

        out["allowed_first_auth_factors"] = (
            capo_cognito_identity_provider.types.allowed_first_auth_factors_list_type._deserialize_aws_json_1_1(
                data["AllowedFirstAuthFactors"]
            )
        )
    return out
