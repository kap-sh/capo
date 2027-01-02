"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#SchemaAttributesListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.schema_attribute_type

SchemaAttributesListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.schema_attribute_type.SchemaAttributeType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SchemaAttributesListType) -> list:
    import capo_cognito_identity_provider.types.schema_attribute_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.schema_attribute_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SchemaAttributesListType:
    import capo_cognito_identity_provider.types.schema_attribute_type

    out: SchemaAttributesListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.schema_attribute_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
