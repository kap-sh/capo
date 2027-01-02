"""Generated from Smithy shape ``com.amazonaws.dynamodb#PutItemInputAttributeMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.attribute_name
    import capo_dynamodb.types.attribute_value

PutItemInputAttributeMap: TypeAlias = dict[
    "capo_dynamodb.types.attribute_name.AttributeName",
    "capo_dynamodb.types.attribute_value.AttributeValue",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: PutItemInputAttributeMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_dynamodb.types.attribute_value

        out[key] = capo_dynamodb.types.attribute_value._serialize_aws_json_1_0(value)
    return out


def _deserialize_aws_json_1_0(data: dict) -> PutItemInputAttributeMap:
    out: PutItemInputAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_dynamodb.types.attribute_value

        out[key] = capo_dynamodb.types.attribute_value._deserialize_aws_json_1_0(value)
    return out
