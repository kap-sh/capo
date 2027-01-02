"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AllowedFirstAuthFactorsListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.auth_factor_type

AllowedFirstAuthFactorsListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.auth_factor_type.AuthFactorType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllowedFirstAuthFactorsListType) -> list:
    import capo_cognito_identity_provider.types.auth_factor_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.auth_factor_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AllowedFirstAuthFactorsListType:
    import capo_cognito_identity_provider.types.auth_factor_type

    out: AllowedFirstAuthFactorsListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.auth_factor_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
