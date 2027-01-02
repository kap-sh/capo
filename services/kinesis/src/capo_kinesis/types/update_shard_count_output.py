"""Generated from Smithy shape ``com.amazonaws.kinesis#UpdateShardCountOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.positive_integer_object
    import capo_kinesis.types.stream_arn
    import capo_kinesis.types.stream_name


class UpdateShardCountOutput(TypedDict, closed=True):
    stream_name: NotRequired["capo_kinesis.types.stream_name.StreamName"]
    """<p>The name of the stream.</p>"""
    current_shard_count: NotRequired[
        "capo_kinesis.types.positive_integer_object.PositiveIntegerObject"
    ]
    """<p>The current number of shards.</p>"""
    target_shard_count: NotRequired[
        "capo_kinesis.types.positive_integer_object.PositiveIntegerObject"
    ]
    """<p>The updated number of shards.</p>"""
    stream_arn: NotRequired["capo_kinesis.types.stream_arn.StreamARN"]
    """<p>The ARN of the stream.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateShardCountOutput:
    out: UpdateShardCountOutput = {}  # type: ignore[typeddict-item]
    if data.get("StreamName") is not None:
        out["stream_name"] = data["StreamName"]
    if data.get("CurrentShardCount") is not None:
        out["current_shard_count"] = data["CurrentShardCount"]
    if data.get("TargetShardCount") is not None:
        out["target_shard_count"] = data["TargetShardCount"]
    if data.get("StreamARN") is not None:
        out["stream_arn"] = data["StreamARN"]
    return out
