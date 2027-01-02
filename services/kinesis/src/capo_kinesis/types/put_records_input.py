"""Generated from Smithy shape ``com.amazonaws.kinesis#PutRecordsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.boolean_object
    import capo_kinesis.types.put_records_request_entry_list
    import capo_kinesis.types.stream_arn
    import capo_kinesis.types.stream_id
    import capo_kinesis.types.stream_name


class PutRecordsInput(TypedDict, closed=True):
    records: (
        "capo_kinesis.types.put_records_request_entry_list.PutRecordsRequestEntryList"
    )
    """<p>The records associated with the request.</p>"""
    stream_name: NotRequired["capo_kinesis.types.stream_name.StreamName"]
    """<p>The stream name associated with the request.</p>"""
    stream_arn: NotRequired["capo_kinesis.types.stream_arn.StreamARN"]
    """<p>The ARN of the stream.</p>"""
    stream_id: NotRequired["capo_kinesis.types.stream_id.StreamId"]
    """<p>Not Implemented. Reserved for future use.</p>"""
    dry_run: NotRequired["capo_kinesis.types.boolean_object.BooleanObject"]
    """<p>Checks if your request will succeed. <code>DryRun</code> is an optional parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutRecordsInput) -> dict:
    out: dict = {}
    import capo_kinesis.types.put_records_request_entry_list

    out["Records"] = (
        capo_kinesis.types.put_records_request_entry_list._serialize_aws_json_1_1(
            value["records"]
        )
    )
    if "stream_name" in value:
        out["StreamName"] = value["stream_name"]
    if "stream_arn" in value:
        out["StreamARN"] = value["stream_arn"]
    if "stream_id" in value:
        out["StreamId"] = value["stream_id"]
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    return out
