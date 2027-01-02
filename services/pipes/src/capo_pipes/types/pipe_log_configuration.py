"""Generated from Smithy shape ``com.amazonaws.pipes#PipeLogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pipes.types.cloudwatch_logs_log_destination
    import capo_pipes.types.firehose_log_destination
    import capo_pipes.types.include_execution_data
    import capo_pipes.types.log_level
    import capo_pipes.types.s3_log_destination


class PipeLogConfiguration(TypedDict, closed=True):
    s3_log_destination: NotRequired[
        "capo_pipes.types.s3_log_destination.S3LogDestination"
    ]
    """<p>The Amazon S3 logging configuration settings for the pipe.</p>"""
    firehose_log_destination: NotRequired[
        "capo_pipes.types.firehose_log_destination.FirehoseLogDestination"
    ]
    """<p>The Amazon Data Firehose logging configuration settings for the pipe.</p>"""
    cloudwatch_logs_log_destination: NotRequired[
        "capo_pipes.types.cloudwatch_logs_log_destination.CloudwatchLogsLogDestination"
    ]
    """<p>The Amazon CloudWatch Logs logging configuration settings for the pipe.</p>"""
    level: NotRequired["capo_pipes.types.log_level.LogLevel"]
    """<p>The level of logging detail to include. This applies to all log destinations for the pipe.</p>"""
    include_execution_data: NotRequired[
        "capo_pipes.types.include_execution_data.IncludeExecutionData"
    ]
    """<p>Whether the execution data (specifically, the <code>payload</code>, <code>awsRequest</code>, and <code>awsResponse</code> fields) is included in the log messages for this pipe.</p> <p>This applies to all log destinations for the pipe.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-logs.html#eb-pipes-logs-execution-data">Including execution data in logs</a> in the <i>Amazon EventBridge User Guide</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipeLogConfiguration:
    out: PipeLogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3LogDestination") is not None:
        import capo_pipes.types.s3_log_destination

        out["s3_log_destination"] = (
            capo_pipes.types.s3_log_destination._deserialize_json(
                data["S3LogDestination"]
            )
        )
    if data.get("FirehoseLogDestination") is not None:
        import capo_pipes.types.firehose_log_destination

        out["firehose_log_destination"] = (
            capo_pipes.types.firehose_log_destination._deserialize_json(
                data["FirehoseLogDestination"]
            )
        )
    if data.get("CloudwatchLogsLogDestination") is not None:
        import capo_pipes.types.cloudwatch_logs_log_destination

        out["cloudwatch_logs_log_destination"] = (
            capo_pipes.types.cloudwatch_logs_log_destination._deserialize_json(
                data["CloudwatchLogsLogDestination"]
            )
        )
    if data.get("Level") is not None:
        out["level"] = data["Level"]
    if data.get("IncludeExecutionData") is not None:
        import capo_pipes.types.include_execution_data

        out["include_execution_data"] = (
            capo_pipes.types.include_execution_data._deserialize_json(
                data["IncludeExecutionData"]
            )
        )
    return out
