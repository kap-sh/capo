"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ScheduledQueryRunSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.error_message
    import capo_timestream_query.types.error_report_location
    import capo_timestream_query.types.execution_stats
    import capo_timestream_query.types.scheduled_query_insights_response
    import capo_timestream_query.types.scheduled_query_run_status
    import capo_timestream_query.types.time


class ScheduledQueryRunSummary(TypedDict, closed=True):
    invocation_time: NotRequired["capo_timestream_query.types.time.Time"]
    """<p>InvocationTime for this run. This is the time at which the query is scheduled to run. Parameter <code>@scheduled_runtime</code> can be used in the query to get the value. </p>"""
    trigger_time: NotRequired["capo_timestream_query.types.time.Time"]
    """<p>The actual time when the query was run.</p>"""
    run_status: NotRequired[
        "capo_timestream_query.types.scheduled_query_run_status.ScheduledQueryRunStatus"
    ]
    """<p>The status of a scheduled query run.</p>"""
    execution_stats: NotRequired[
        "capo_timestream_query.types.execution_stats.ExecutionStats"
    ]
    """<p>Runtime statistics for a scheduled run.</p>"""
    query_insights_response: NotRequired[
        "capo_timestream_query.types.scheduled_query_insights_response.ScheduledQueryInsightsResponse"
    ]
    """<p>Provides various insights and metrics related to the run summary of the scheduled query.</p>"""
    error_report_location: NotRequired[
        "capo_timestream_query.types.error_report_location.ErrorReportLocation"
    ]
    """<p>S3 location for error report.</p>"""
    failure_reason: NotRequired[
        "capo_timestream_query.types.error_message.ErrorMessage"
    ]
    """<p>Error message for the scheduled query in case of failure. You might have to look at the error report to get more detailed error reasons. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ScheduledQueryRunSummary:
    out: ScheduledQueryRunSummary = {}  # type: ignore[typeddict-item]
    if data.get("InvocationTime") is not None:
        import capo_timestream_query.types.time

        out["invocation_time"] = (
            capo_timestream_query.types.time._deserialize_aws_json_1_0(
                data["InvocationTime"]
            )
        )
    if data.get("TriggerTime") is not None:
        import capo_timestream_query.types.time

        out["trigger_time"] = (
            capo_timestream_query.types.time._deserialize_aws_json_1_0(
                data["TriggerTime"]
            )
        )
    if data.get("RunStatus") is not None:
        import capo_timestream_query.types.scheduled_query_run_status

        out["run_status"] = (
            capo_timestream_query.types.scheduled_query_run_status._deserialize_aws_json_1_0(
                data["RunStatus"]
            )
        )
    if data.get("ExecutionStats") is not None:
        import capo_timestream_query.types.execution_stats

        out["execution_stats"] = (
            capo_timestream_query.types.execution_stats._deserialize_aws_json_1_0(
                data["ExecutionStats"]
            )
        )
    if data.get("QueryInsightsResponse") is not None:
        import capo_timestream_query.types.scheduled_query_insights_response

        out["query_insights_response"] = (
            capo_timestream_query.types.scheduled_query_insights_response._deserialize_aws_json_1_0(
                data["QueryInsightsResponse"]
            )
        )
    if data.get("ErrorReportLocation") is not None:
        import capo_timestream_query.types.error_report_location

        out["error_report_location"] = (
            capo_timestream_query.types.error_report_location._deserialize_aws_json_1_0(
                data["ErrorReportLocation"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
