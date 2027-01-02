"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#BlockedIPRangeListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type

BlockedIPRangeListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.string_type.StringType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BlockedIPRangeListType) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> BlockedIPRangeListType:
    return [item for item in data if item is not None]
