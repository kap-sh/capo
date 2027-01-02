"""Generated from Smithy shape ``com.amazonaws.sqs#MessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.message

MessageList: TypeAlias = list["capo_sqs.types.message.Message"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> MessageList:
    import capo_sqs.types.message

    out: MessageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sqs.types.message._deserialize_aws_json_1_0(item))
    return out
