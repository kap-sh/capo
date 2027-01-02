"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AliasAttributesListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.alias_attribute_type

AliasAttributesListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.alias_attribute_type.AliasAttributeType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AliasAttributesListType) -> list:
    import capo_cognito_identity_provider.types.alias_attribute_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.alias_attribute_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AliasAttributesListType:
    import capo_cognito_identity_provider.types.alias_attribute_type

    out: AliasAttributesListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.alias_attribute_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
