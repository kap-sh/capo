"""Generated from Smithy shape ``com.amazonaws.kinesis#UpdateStreamWarmThroughputOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.stream_arn
    import capo_kinesis.types.stream_name
    import capo_kinesis.types.warm_throughput_object


class UpdateStreamWarmThroughputOutput(TypedDict, closed=True):
    stream_arn: NotRequired["capo_kinesis.types.stream_arn.StreamARN"]
    """<p>The ARN of the stream that was updated.</p>"""
    stream_name: NotRequired["capo_kinesis.types.stream_name.StreamName"]
    """<p>The name of the stream that was updated.</p>"""
    warm_throughput: NotRequired[
        "capo_kinesis.types.warm_throughput_object.WarmThroughputObject"
    ]
    """<p>Specifies the updated warm throughput configuration for your data stream.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateStreamWarmThroughputOutput:
    out: UpdateStreamWarmThroughputOutput = {}  # type: ignore[typeddict-item]
    if data.get("StreamARN") is not None:
        out["stream_arn"] = data["StreamARN"]
    if data.get("StreamName") is not None:
        out["stream_name"] = data["StreamName"]
    if data.get("WarmThroughput") is not None:
        import capo_kinesis.types.warm_throughput_object

        out["warm_throughput"] = (
            capo_kinesis.types.warm_throughput_object._deserialize_aws_json_1_1(
                data["WarmThroughput"]
            )
        )
    return out
