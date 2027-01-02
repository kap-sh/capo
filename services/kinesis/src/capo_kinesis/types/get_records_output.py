"""Generated from Smithy shape ``com.amazonaws.kinesis#GetRecordsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.child_shard_list
    import capo_kinesis.types.millis_behind_latest
    import capo_kinesis.types.record_list
    import capo_kinesis.types.shard_iterator


class GetRecordsOutput(TypedDict, closed=True):
    records: "capo_kinesis.types.record_list.RecordList"
    """<p>The data records retrieved from the shard.</p>"""
    next_shard_iterator: NotRequired["capo_kinesis.types.shard_iterator.ShardIterator"]
    """<p>The next position in the shard from which to start sequentially reading data records. If set to <code>null</code>, the shard has been closed and the requested iterator does not return any more data. </p>"""
    millis_behind_latest: NotRequired[
        "capo_kinesis.types.millis_behind_latest.MillisBehindLatest"
    ]
    """<p>The number of milliseconds the <a>GetRecords</a> response is from the tip of the stream, indicating how far behind current time the consumer is. A value of zero indicates that record processing is caught up, and there are no new records to process at this moment.</p>"""
    child_shards: NotRequired["capo_kinesis.types.child_shard_list.ChildShardList"]
    """<p>The list of the current shard's child shards, returned in the <code>GetRecords</code> API's response only when the end of the current shard is reached.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRecordsOutput:
    out: GetRecordsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Records") is not None:
        import capo_kinesis.types.record_list

        out["records"] = capo_kinesis.types.record_list._deserialize_aws_json_1_1(
            data["Records"]
        )
    else:
        out["records"] = []
    if data.get("NextShardIterator") is not None:
        out["next_shard_iterator"] = data["NextShardIterator"]
    if data.get("MillisBehindLatest") is not None:
        out["millis_behind_latest"] = data["MillisBehindLatest"]
    if data.get("ChildShards") is not None:
        import capo_kinesis.types.child_shard_list

        out["child_shards"] = (
            capo_kinesis.types.child_shard_list._deserialize_aws_json_1_1(
                data["ChildShards"]
            )
        )
    return out
