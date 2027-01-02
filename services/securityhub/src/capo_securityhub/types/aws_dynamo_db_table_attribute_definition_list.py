"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsDynamoDbTableAttributeDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_dynamo_db_table_attribute_definition

AwsDynamoDbTableAttributeDefinitionList: TypeAlias = list[
    "capo_securityhub.types.aws_dynamo_db_table_attribute_definition.AwsDynamoDbTableAttributeDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsDynamoDbTableAttributeDefinitionList) -> list:
    import capo_securityhub.types.aws_dynamo_db_table_attribute_definition

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_dynamo_db_table_attribute_definition._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsDynamoDbTableAttributeDefinitionList:
    import capo_securityhub.types.aws_dynamo_db_table_attribute_definition

    out: AwsDynamoDbTableAttributeDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_dynamo_db_table_attribute_definition._deserialize_json(
                item
            )
        )
    return out
