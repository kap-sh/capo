"""Generated from Smithy shape ``com.amazonaws.kinesis#AcknowledgeDeadLetterQueueRecordsRequestEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.receipt_handle


class AcknowledgeDeadLetterQueueRecordsRequestEntry(TypedDict, closed=True):
    receipt_handle: "capo_kinesis.types.receipt_handle.ReceiptHandle"
    """<p>The receipt handle of the record to acknowledge, as returned by <a>ReceiveDeadLetterQueueRecords</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: AcknowledgeDeadLetterQueueRecordsRequestEntry,
) -> dict:
    out: dict = {}
    out["ReceiptHandle"] = value["receipt_handle"]
    return out
