"""Generated from Smithy shape ``com.amazonaws.sqs#AttributeNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.queue_attribute_name

AttributeNameList: TypeAlias = list[
    "capo_sqs.types.queue_attribute_name.QueueAttributeName"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AttributeNameList) -> list:
    import capo_sqs.types.queue_attribute_name

    out: list = []
    for item in value:
        out.append(capo_sqs.types.queue_attribute_name._serialize_aws_json_1_0(item))
    return out
