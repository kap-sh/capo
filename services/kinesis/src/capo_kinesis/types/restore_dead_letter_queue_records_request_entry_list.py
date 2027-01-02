"""Generated from Smithy shape ``com.amazonaws.kinesis#RestoreDeadLetterQueueRecordsRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.restore_dead_letter_queue_records_request_entry

RestoreDeadLetterQueueRecordsRequestEntryList: TypeAlias = list[
    "capo_kinesis.types.restore_dead_letter_queue_records_request_entry.RestoreDeadLetterQueueRecordsRequestEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: RestoreDeadLetterQueueRecordsRequestEntryList,
) -> list:
    import capo_kinesis.types.restore_dead_letter_queue_records_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_kinesis.types.restore_dead_letter_queue_records_request_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out
