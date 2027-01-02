"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#GetRecordsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.iterator_description
    import capo_keyspacesstreams.types.record_list
    import capo_keyspacesstreams.types.shard_iterator


class GetRecordsOutput(TypedDict, closed=True):
    change_records: NotRequired["capo_keyspacesstreams.types.record_list.RecordList"]
    """<p> An array of change data records retrieved from the specified shard. Each record represents a single data modification (insert, update, or delete) to a row in the Amazon Keyspaces table. Records include the primary key columns and information about what data was modified. </p>"""
    next_shard_iterator: NotRequired[
        "capo_keyspacesstreams.types.shard_iterator.ShardIterator"
    ]
    """<p> The next position in the shard from which to start sequentially reading data records. If null, the shard has been closed and the requested iterator will not return any more data. </p>"""
    iterator_description: NotRequired[
        "capo_keyspacesstreams.types.iterator_description.IteratorDescription"
    ]
    """<p> Provides information about the current iterator at the time GetRecords request was processed by Keyspaces. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetRecordsOutput:
    out: GetRecordsOutput = {}  # type: ignore[typeddict-item]
    if data.get("changeRecords") is not None:
        import capo_keyspacesstreams.types.record_list

        out["change_records"] = (
            capo_keyspacesstreams.types.record_list._deserialize_aws_json_1_0(
                data["changeRecords"]
            )
        )
    if data.get("nextShardIterator") is not None:
        out["next_shard_iterator"] = data["nextShardIterator"]
    if data.get("iteratorDescription") is not None:
        import capo_keyspacesstreams.types.iterator_description

        out["iterator_description"] = (
            capo_keyspacesstreams.types.iterator_description._deserialize_aws_json_1_0(
                data["iteratorDescription"]
            )
        )
    return out
