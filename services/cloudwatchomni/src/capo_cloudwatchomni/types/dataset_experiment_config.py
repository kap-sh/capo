"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DatasetExperimentConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.execution_role_arn
    import capo_cloudwatchomni.types.log_group_name
    import capo_cloudwatchomni.types.trace_log_group_list


class DatasetExperimentConfig(TypedDict, closed=True):
    execution_role_arn: "capo_cloudwatchomni.types.execution_role_arn.ExecutionRoleArn"
    """The ARN of the IAM role that the service assumes to perform hosted runs and write run records."""
    results_log_group: "capo_cloudwatchomni.types.log_group_name.LogGroupName"
    """The name of a Standard-class log group in the caller's account for run results. Each run writes to its own log stream in it."""
    trace_log_groups: NotRequired[
        "capo_cloudwatchomni.types.trace_log_group_list.TraceLogGroupList"
    ]
    """The log groups that contain the target's spans, if they are not in aws/spans. 1 to 10 log groups."""
    collect_trace_stats: NotRequired["bool"]
    """Whether to collect statistics from the agent's spans after each run ends. When true, the service collects them for the run's cases (models, tools, calls, tokens, latency, and failures) and includes them on the run as traceStats. When absent or false, runs have no trace stats. When true, the execution role needs telemetry query permissions, and the queries are billed to the caller's account. The service verifies the role's access when this is set: the call fails with TRACE_STATS_ACCESS_DENIED if access is denied, with TRACE_STATS_CHECK_FAILED if the check fails for another reason, and with TRACE_STATS_UNAVAILABLE where trace stats are not yet available."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DatasetExperimentConfig) -> dict:
    out: dict = {}
    out["executionRoleArn"] = value["execution_role_arn"]
    out["resultsLogGroup"] = value["results_log_group"]
    if "trace_log_groups" in value:
        import capo_cloudwatchomni.types.trace_log_group_list

        out["traceLogGroups"] = (
            capo_cloudwatchomni.types.trace_log_group_list._serialize_cbor(
                value["trace_log_groups"]
            )
        )
    if "collect_trace_stats" in value:
        out["collectTraceStats"] = value["collect_trace_stats"]
    return out


def _deserialize_cbor(data: dict) -> DatasetExperimentConfig:
    out: DatasetExperimentConfig = {}  # type: ignore[typeddict-item]
    if data.get("executionRoleArn") is not None:
        out["execution_role_arn"] = data["executionRoleArn"]
    else:
        out["execution_role_arn"] = ""
    if data.get("resultsLogGroup") is not None:
        out["results_log_group"] = data["resultsLogGroup"]
    else:
        out["results_log_group"] = ""
    if data.get("traceLogGroups") is not None:
        import capo_cloudwatchomni.types.trace_log_group_list

        out["trace_log_groups"] = (
            capo_cloudwatchomni.types.trace_log_group_list._deserialize_cbor(
                data["traceLogGroups"]
            )
        )
    if data.get("collectTraceStats") is not None:
        out["collect_trace_stats"] = data["collectTraceStats"]
    return out
