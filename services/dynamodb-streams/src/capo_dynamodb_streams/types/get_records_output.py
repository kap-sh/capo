"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#GetRecordsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.record_list
    import capo_dynamodb_streams.types.shard_iterator


class GetRecordsOutput(TypedDict, closed=True):
    records: NotRequired["capo_dynamodb_streams.types.record_list.RecordList"]
    """<p>The stream records from the shard, which were retrieved using the shard iterator.</p>"""
    next_shard_iterator: NotRequired[
        "capo_dynamodb_streams.types.shard_iterator.ShardIterator"
    ]
    """<p>The next position in the shard from which to start sequentially reading stream records. If set to <code>null</code>, the shard has been closed and the requested iterator will not return any more data.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetRecordsOutput:
    out: GetRecordsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Records") is not None:
        import capo_dynamodb_streams.types.record_list

        out["records"] = (
            capo_dynamodb_streams.types.record_list._deserialize_aws_json_1_0(
                data["Records"]
            )
        )
    if data.get("NextShardIterator") is not None:
        out["next_shard_iterator"] = data["NextShardIterator"]
    return out
