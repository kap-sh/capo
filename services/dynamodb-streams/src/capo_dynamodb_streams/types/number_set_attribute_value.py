"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#NumberSetAttributeValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.number_attribute_value

NumberSetAttributeValue: TypeAlias = list[
    "capo_dynamodb_streams.types.number_attribute_value.NumberAttributeValue"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> NumberSetAttributeValue:
    return [item for item in data if item is not None]
