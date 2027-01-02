"""Generated from Smithy shape ``com.amazonaws.sqs#ChangeMessageVisibilityBatchRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.change_message_visibility_batch_request_entry

ChangeMessageVisibilityBatchRequestEntryList: TypeAlias = list[
    "capo_sqs.types.change_message_visibility_batch_request_entry.ChangeMessageVisibilityBatchRequestEntry"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: ChangeMessageVisibilityBatchRequestEntryList,
) -> list:
    import capo_sqs.types.change_message_visibility_batch_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_sqs.types.change_message_visibility_batch_request_entry._serialize_aws_json_1_0(
                item
            )
        )
    return out
