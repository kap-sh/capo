"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#KeySchema``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.key_schema_element

KeySchema: TypeAlias = list[
    "capo_dynamodb_streams.types.key_schema_element.KeySchemaElement"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> KeySchema:
    import capo_dynamodb_streams.types.key_schema_element

    out: KeySchema = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb_streams.types.key_schema_element._deserialize_aws_json_1_0(
                item
            )
        )
    return out
