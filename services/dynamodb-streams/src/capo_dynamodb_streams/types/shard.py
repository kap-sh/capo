"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#Shard``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.sequence_number_range
    import capo_dynamodb_streams.types.shard_id


class Shard(TypedDict, closed=True):
    shard_id: NotRequired["capo_dynamodb_streams.types.shard_id.ShardId"]
    """<p>The system-generated identifier for this shard.</p>"""
    sequence_number_range: NotRequired[
        "capo_dynamodb_streams.types.sequence_number_range.SequenceNumberRange"
    ]
    """<p>The range of possible sequence numbers for the shard.</p>"""
    parent_shard_id: NotRequired["capo_dynamodb_streams.types.shard_id.ShardId"]
    """<p>The shard ID of the current shard's parent.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Shard:
    out: Shard = {}  # type: ignore[typeddict-item]
    if data.get("ShardId") is not None:
        out["shard_id"] = data["ShardId"]
    if data.get("SequenceNumberRange") is not None:
        import capo_dynamodb_streams.types.sequence_number_range

        out["sequence_number_range"] = (
            capo_dynamodb_streams.types.sequence_number_range._deserialize_aws_json_1_0(
                data["SequenceNumberRange"]
            )
        )
    if data.get("ParentShardId") is not None:
        out["parent_shard_id"] = data["ParentShardId"]
    return out
