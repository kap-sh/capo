"""Generated from Smithy shape ``com.amazonaws.firehose#PutRecordBatchInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.delivery_stream_name
    import capo_firehose.types.put_record_batch_request_entry_list


class PutRecordBatchInput(TypedDict, closed=True):
    delivery_stream_name: "capo_firehose.types.delivery_stream_name.DeliveryStreamName"
    """<p>The name of the Firehose stream.</p>"""
    records: "capo_firehose.types.put_record_batch_request_entry_list.PutRecordBatchRequestEntryList"
    """<p>One or more records.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutRecordBatchInput) -> dict:
    out: dict = {}
    out["DeliveryStreamName"] = value["delivery_stream_name"]
    import capo_firehose.types.put_record_batch_request_entry_list

    out["Records"] = (
        capo_firehose.types.put_record_batch_request_entry_list._serialize_aws_json_1_1(
            value["records"]
        )
    )
    return out
