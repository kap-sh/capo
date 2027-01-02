"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UsernameAttributesListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.username_attribute_type

UsernameAttributesListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.username_attribute_type.UsernameAttributeType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UsernameAttributesListType) -> list:
    import capo_cognito_identity_provider.types.username_attribute_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.username_attribute_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> UsernameAttributesListType:
    import capo_cognito_identity_provider.types.username_attribute_type

    out: UsernameAttributesListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.username_attribute_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
