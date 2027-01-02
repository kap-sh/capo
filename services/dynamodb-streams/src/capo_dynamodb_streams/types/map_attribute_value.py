"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#MapAttributeValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.attribute_name
    import capo_dynamodb_streams.types.attribute_value

MapAttributeValue: TypeAlias = dict[
    "capo_dynamodb_streams.types.attribute_name.AttributeName",
    "capo_dynamodb_streams.types.attribute_value.AttributeValue",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> MapAttributeValue:
    out: MapAttributeValue = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_dynamodb_streams.types.attribute_value

        out[key] = (
            capo_dynamodb_streams.types.attribute_value._deserialize_aws_json_1_0(value)
        )
    return out
