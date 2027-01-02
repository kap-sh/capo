"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UserPoolListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_pool_description_type

UserPoolListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.user_pool_description_type.UserPoolDescriptionType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserPoolListType:
    import capo_cognito_identity_provider.types.user_pool_description_type

    out: UserPoolListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.user_pool_description_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
