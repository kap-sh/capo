"""Generated from Smithy shape ``com.amazonaws.kinesis#EnhancedMonitoringOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.metrics_name_list
    import capo_kinesis.types.stream_arn
    import capo_kinesis.types.stream_name


class EnhancedMonitoringOutput(TypedDict, closed=True):
    stream_name: NotRequired["capo_kinesis.types.stream_name.StreamName"]
    """<p>The name of the Kinesis data stream.</p>"""
    current_shard_level_metrics: NotRequired[
        "capo_kinesis.types.metrics_name_list.MetricsNameList"
    ]
    """<p>Represents the current state of the metrics that are in the enhanced state before the operation.</p>"""
    desired_shard_level_metrics: NotRequired[
        "capo_kinesis.types.metrics_name_list.MetricsNameList"
    ]
    """<p>Represents the list of all the metrics that would be in the enhanced state after the operation.</p>"""
    stream_arn: NotRequired["capo_kinesis.types.stream_arn.StreamARN"]
    """<p>The ARN of the stream.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnhancedMonitoringOutput:
    out: EnhancedMonitoringOutput = {}  # type: ignore[typeddict-item]
    if data.get("StreamName") is not None:
        out["stream_name"] = data["StreamName"]
    if data.get("CurrentShardLevelMetrics") is not None:
        import capo_kinesis.types.metrics_name_list

        out["current_shard_level_metrics"] = (
            capo_kinesis.types.metrics_name_list._deserialize_aws_json_1_1(
                data["CurrentShardLevelMetrics"]
            )
        )
    if data.get("DesiredShardLevelMetrics") is not None:
        import capo_kinesis.types.metrics_name_list

        out["desired_shard_level_metrics"] = (
            capo_kinesis.types.metrics_name_list._deserialize_aws_json_1_1(
                data["DesiredShardLevelMetrics"]
            )
        )
    if data.get("StreamARN") is not None:
        out["stream_arn"] = data["StreamARN"]
    return out
