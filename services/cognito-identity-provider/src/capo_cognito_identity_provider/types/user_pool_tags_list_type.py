"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UserPoolTagsListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.tag_keys_type

UserPoolTagsListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.tag_keys_type.TagKeysType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UserPoolTagsListType) -> list:
    return list(value)
