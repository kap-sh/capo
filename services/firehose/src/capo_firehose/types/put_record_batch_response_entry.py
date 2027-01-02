"""Generated from Smithy shape ``com.amazonaws.firehose#PutRecordBatchResponseEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.error_code
    import capo_firehose.types.error_message
    import capo_firehose.types.put_response_record_id


class PutRecordBatchResponseEntry(TypedDict, closed=True):
    record_id: NotRequired[
        "capo_firehose.types.put_response_record_id.PutResponseRecordId"
    ]
    """<p>The ID of the record.</p>"""
    error_code: NotRequired["capo_firehose.types.error_code.ErrorCode"]
    """<p>The error code for an individual record result.</p>"""
    error_message: NotRequired["capo_firehose.types.error_message.ErrorMessage"]
    """<p>The error message for an individual record result.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRecordBatchResponseEntry:
    out: PutRecordBatchResponseEntry = {}  # type: ignore[typeddict-item]
    if data.get("RecordId") is not None:
        out["record_id"] = data["RecordId"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
