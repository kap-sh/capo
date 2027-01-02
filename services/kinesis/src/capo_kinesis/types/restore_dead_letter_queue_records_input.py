"""Generated from Smithy shape ``com.amazonaws.kinesis#RestoreDeadLetterQueueRecordsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.queue_arn
    import capo_kinesis.types.restore_dead_letter_queue_records_request_entry_list


class RestoreDeadLetterQueueRecordsInput(TypedDict, closed=True):
    queue_arn: "capo_kinesis.types.queue_arn.QueueARN"
    """<p>The ARN of the queue whose dead-letter records are restored.</p>"""
    entries: "capo_kinesis.types.restore_dead_letter_queue_records_request_entry_list.RestoreDeadLetterQueueRecordsRequestEntryList"
    """<p>The dead-letter records to restore, identified by their receipt handles.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RestoreDeadLetterQueueRecordsInput) -> dict:
    out: dict = {}
    out["QueueARN"] = value["queue_arn"]
    import capo_kinesis.types.restore_dead_letter_queue_records_request_entry_list

    out["Entries"] = (
        capo_kinesis.types.restore_dead_letter_queue_records_request_entry_list._serialize_aws_json_1_1(
            value["entries"]
        )
    )
    return out
