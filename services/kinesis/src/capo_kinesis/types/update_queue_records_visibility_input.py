"""Generated from Smithy shape ``com.amazonaws.kinesis#UpdateQueueRecordsVisibilityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.queue_arn
    import capo_kinesis.types.update_queue_records_visibility_request_entry_list


class UpdateQueueRecordsVisibilityInput(TypedDict, closed=True):
    queue_arn: "capo_kinesis.types.queue_arn.QueueARN"
    """<p>The ARN of the queue the records were received from.</p>"""
    entries: "capo_kinesis.types.update_queue_records_visibility_request_entry_list.UpdateQueueRecordsVisibilityRequestEntryList"
    """<p>The records whose visibility timeout is changed, identified by their receipt handles, and the new visibility timeout for each.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateQueueRecordsVisibilityInput) -> dict:
    out: dict = {}
    out["QueueARN"] = value["queue_arn"]
    import capo_kinesis.types.update_queue_records_visibility_request_entry_list

    out["Entries"] = (
        capo_kinesis.types.update_queue_records_visibility_request_entry_list._serialize_aws_json_1_1(
            value["entries"]
        )
    )
    return out
