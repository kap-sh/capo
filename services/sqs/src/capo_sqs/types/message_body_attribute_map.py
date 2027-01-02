"""Generated from Smithy shape ``com.amazonaws.sqs#MessageBodyAttributeMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.message_attribute_value
    import capo_sqs.types.string

MessageBodyAttributeMap: TypeAlias = dict[
    "capo_sqs.types.string.String",
    "capo_sqs.types.message_attribute_value.MessageAttributeValue",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: MessageBodyAttributeMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_sqs.types.message_attribute_value

        out[key] = capo_sqs.types.message_attribute_value._serialize_aws_json_1_0(value)
    return out


def _deserialize_aws_json_1_0(data: dict) -> MessageBodyAttributeMap:
    out: MessageBodyAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sqs.types.message_attribute_value

        out[key] = capo_sqs.types.message_attribute_value._deserialize_aws_json_1_0(
            value
        )
    return out
