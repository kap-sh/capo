"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#ListAttributeValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.attribute_value

ListAttributeValue: TypeAlias = list[
    "capo_dynamodb_streams.types.attribute_value.AttributeValue"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ListAttributeValue:
    import capo_dynamodb_streams.types.attribute_value

    out: ListAttributeValue = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb_streams.types.attribute_value._deserialize_aws_json_1_0(item)
        )
    return out
