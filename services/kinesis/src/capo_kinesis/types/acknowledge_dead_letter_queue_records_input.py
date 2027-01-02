"""Generated from Smithy shape ``com.amazonaws.kinesis#AcknowledgeDeadLetterQueueRecordsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry_list
    import capo_kinesis.types.queue_arn


class AcknowledgeDeadLetterQueueRecordsInput(TypedDict, closed=True):
    queue_arn: "capo_kinesis.types.queue_arn.QueueARN"
    """<p>The ARN of the queue whose dead-letter records are acknowledged.</p>"""
    entries: "capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry_list.AcknowledgeDeadLetterQueueRecordsRequestEntryList"
    """<p>The dead-letter records to acknowledge, identified by their receipt handles.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcknowledgeDeadLetterQueueRecordsInput) -> dict:
    out: dict = {}
    out["QueueARN"] = value["queue_arn"]
    import capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry_list

    out["Entries"] = (
        capo_kinesis.types.acknowledge_dead_letter_queue_records_request_entry_list._serialize_aws_json_1_1(
            value["entries"]
        )
    )
    return out
