"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UserMFASettingListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type

UserMFASettingListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.string_type.StringType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserMFASettingListType:
    return [item for item in data if item is not None]
