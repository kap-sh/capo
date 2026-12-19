"""Generated from Smithy shape ``com.amazonaws.lambda#StopDurableExecutionsByFunctionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.boolean
    import capo_lambda.types.execution_timestamp
    import capo_lambda.types.long
    import capo_lambda.types.numeric_latest_published_or_alias_qualifier
    import capo_lambda.types.stop_durable_executions_by_function_status_filter_list
    import capo_lambda.types.stop_reason


class StopDurableExecutionsByFunctionDetails(TypedDict, closed=True):
    qualifier: NotRequired[
        "capo_lambda.types.numeric_latest_published_or_alias_qualifier.NumericLatestPublishedOrAliasQualifier"
    ]
    """<p>The function version whose executions the job stops. This field isn't present for a job that covers all versions.</p>"""
    execution_statuses: NotRequired[
        "capo_lambda.types.stop_durable_executions_by_function_status_filter_list.StopDurableExecutionsByFunctionStatusFilterList"
    ]
    """<p>The statuses of the executions that the job stops.</p>"""
    started_before: NotRequired[
        "capo_lambda.types.execution_timestamp.ExecutionTimestamp"
    ]
    """<p>The job stops only executions that started before this time. If you didn't specify <code>StartedBefore</code> in the request, this is the time when Lambda received the request.</p>"""
    dry_run: "capo_lambda.types.boolean.Boolean"
    """<p>Specifies whether the job is a dry run, which counts the matching executions without stopping them.</p>"""
    approximate_executions_to_stop_count: "capo_lambda.types.long.Long"
    """<p>The approximate number of executions that matched the filters when the job counted them, before it started stopping executions. While the job is counting, this value increases. Because executions can start, finish, or change status while the job runs, the number of executions that the job stops can differ from this count.</p>"""
    stopped_execution_count: "capo_lambda.types.long.Long"
    """<p>The number of executions that the job has stopped. This count also includes executions that had already finished when the job reached them, so it can be higher than the number of executions that the job changed to <code>STOPPED</code>. For a dry run, this value is 0.</p>"""
    stop_reason: NotRequired["capo_lambda.types.stop_reason.StopReason"]
    """<p>The reason that you specified when you started the job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopDurableExecutionsByFunctionDetails) -> dict:
    out: dict = {}
    if "qualifier" in value:
        out["Qualifier"] = value["qualifier"]
    if "execution_statuses" in value:
        import capo_lambda.types.stop_durable_executions_by_function_status_filter_list

        out["ExecutionStatuses"] = (
            capo_lambda.types.stop_durable_executions_by_function_status_filter_list.serialize_json(
                value["execution_statuses"]
            )
        )
    if "started_before" in value:
        import capo_lambda.types.execution_timestamp

        out["StartedBefore"] = capo_lambda.types.execution_timestamp.serialize_json(
            value["started_before"]
        )
    out["DryRun"] = value.get("dry_run", False)
    out["ApproximateExecutionsToStopCount"] = value.get(
        "approximate_executions_to_stop_count", 0
    )
    out["StoppedExecutionCount"] = value.get("stopped_execution_count", 0)
    if "stop_reason" in value:
        out["StopReason"] = value["stop_reason"]
    return out


def deserialize_json(data: dict) -> StopDurableExecutionsByFunctionDetails:
    out: StopDurableExecutionsByFunctionDetails = {}  # type: ignore[typeddict-item]
    if data.get("Qualifier") is not None:
        out["qualifier"] = data["Qualifier"]
    if data.get("ExecutionStatuses") is not None:
        import capo_lambda.types.stop_durable_executions_by_function_status_filter_list

        out["execution_statuses"] = (
            capo_lambda.types.stop_durable_executions_by_function_status_filter_list.deserialize_json(
                data["ExecutionStatuses"]
            )
        )
    if data.get("StartedBefore") is not None:
        import capo_lambda.types.execution_timestamp

        out["started_before"] = capo_lambda.types.execution_timestamp.deserialize_json(
            data["StartedBefore"]
        )
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    else:
        out["dry_run"] = False
    if data.get("ApproximateExecutionsToStopCount") is not None:
        out["approximate_executions_to_stop_count"] = data[
            "ApproximateExecutionsToStopCount"
        ]
    else:
        out["approximate_executions_to_stop_count"] = 0
    if data.get("StoppedExecutionCount") is not None:
        out["stopped_execution_count"] = data["StoppedExecutionCount"]
    else:
        out["stopped_execution_count"] = 0
    if data.get("StopReason") is not None:
        out["stop_reason"] = data["StopReason"]
    return out
