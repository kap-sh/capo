"""Generated from Smithy shape ``com.amazonaws.kinesis#AcknowledgeDeadLetterQueueRecordsRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry

AcknowledgeDeadLetterQueueRecordsRequestEntryList: TypeAlias = list[
    "capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry.AcknowledgeDeadLetterQueueRecordsRequestEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: AcknowledgeDeadLetterQueueRecordsRequestEntryList,
) -> list:
    import capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out
