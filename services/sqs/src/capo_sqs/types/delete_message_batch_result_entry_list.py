"""Generated from Smithy shape ``com.amazonaws.sqs#DeleteMessageBatchResultEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.delete_message_batch_result_entry

DeleteMessageBatchResultEntryList: TypeAlias = list[
    "capo_sqs.types.delete_message_batch_result_entry.DeleteMessageBatchResultEntry"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DeleteMessageBatchResultEntryList:
    import capo_sqs.types.delete_message_batch_result_entry

    out: DeleteMessageBatchResultEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sqs.types.delete_message_batch_result_entry._deserialize_aws_json_1_0(
                item
            )
        )
    return out
