"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#GetShardIteratorOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.shard_iterator


class GetShardIteratorOutput(TypedDict, closed=True):
    shard_iterator: NotRequired[
        "capo_keyspacesstreams.types.shard_iterator.ShardIterator"
    ]
    """<p> The unique identifier for the shard iterator. This value is used in the <code>GetRecords</code> operation to retrieve data records from the specified shard. Each shard iterator expires 15 minutes after it is returned to the requester. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetShardIteratorOutput:
    out: GetShardIteratorOutput = {}  # type: ignore[typeddict-item]
    if data.get("shardIterator") is not None:
        out["shard_iterator"] = data["shardIterator"]
    return out
