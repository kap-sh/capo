"""Generated from Smithy shape ``com.amazonaws.kinesis#UpdateDeadLetterQueueRecordsVisibilityRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.update_dead_letter_queue_records_visibility_request_entry

UpdateDeadLetterQueueRecordsVisibilityRequestEntryList: TypeAlias = list[
    "capo_kinesis.types.update_dead_letter_queue_records_visibility_request_entry.UpdateDeadLetterQueueRecordsVisibilityRequestEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: UpdateDeadLetterQueueRecordsVisibilityRequestEntryList,
) -> list:
    import capo_kinesis.types.update_dead_letter_queue_records_visibility_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_kinesis.types.update_dead_letter_queue_records_visibility_request_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out
