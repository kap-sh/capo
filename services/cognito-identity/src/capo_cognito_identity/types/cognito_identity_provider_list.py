"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#CognitoIdentityProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity.types.cognito_identity_provider

CognitoIdentityProviderList: TypeAlias = list[
    "capo_cognito_identity.types.cognito_identity_provider.CognitoIdentityProvider"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CognitoIdentityProviderList) -> list:
    import capo_cognito_identity.types.cognito_identity_provider

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity.types.cognito_identity_provider._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> CognitoIdentityProviderList:
    import capo_cognito_identity.types.cognito_identity_provider

    out: CognitoIdentityProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity.types.cognito_identity_provider._deserialize_aws_json_1_1(
                item
            )
        )
    return out
