"""Generated from Smithy shape ``com.amazonaws.sqs#ChangeMessageVisibilityBatchResultEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.change_message_visibility_batch_result_entry

ChangeMessageVisibilityBatchResultEntryList: TypeAlias = list[
    "capo_sqs.types.change_message_visibility_batch_result_entry.ChangeMessageVisibilityBatchResultEntry"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> ChangeMessageVisibilityBatchResultEntryList:
    import capo_sqs.types.change_message_visibility_batch_result_entry

    out: ChangeMessageVisibilityBatchResultEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sqs.types.change_message_visibility_batch_result_entry._deserialize_aws_json_1_0(
                item
            )
        )
    return out
