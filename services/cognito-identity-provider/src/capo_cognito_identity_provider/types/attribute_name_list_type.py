"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AttributeNameListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.attribute_name_type

AttributeNameListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.attribute_name_type.AttributeNameType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttributeNameListType) -> list:
    return list(value)
