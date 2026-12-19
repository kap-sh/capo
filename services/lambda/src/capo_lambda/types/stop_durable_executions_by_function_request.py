"""Generated from Smithy shape ``com.amazonaws.lambda#StopDurableExecutionsByFunctionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.boolean
    import capo_lambda.types.execution_timestamp
    import capo_lambda.types.namespaced_function_name
    import capo_lambda.types.numeric_latest_published_or_alias_qualifier
    import capo_lambda.types.stop_durable_executions_by_function_status_filter_list
    import capo_lambda.types.stop_reason


class StopDurableExecutionsByFunctionRequest(TypedDict, closed=True):
    function_name: "capo_lambda.types.namespaced_function_name.NamespacedFunctionName"
    """<p>The name or ARN of the Lambda durable function. You can specify the function in one of the following formats:</p> <ul> <li> <p>Function name, such as <code>my-function</code> or <code>my-function:1</code> with a version.</p> </li> <li> <p>Function ARN, such as <code>arn:aws:lambda:us-west-2:123456789012:function:my-function</code>.</p> </li> <li> <p>Partial ARN, such as <code>123456789012:function:my-function</code>.</p> </li> </ul> <p>You can append a version number or <code>$LATEST</code> to any of the formats. For a function that uses Lambda Managed Instances, you can also append <code>$LATEST.PUBLISHED</code>. You can't specify an alias. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.</p>"""
    execution_statuses: "capo_lambda.types.stop_durable_executions_by_function_status_filter_list.StopDurableExecutionsByFunctionStatusFilterList"
    """<p>The statuses of the executions to stop. Specify <code>RUNNING</code>, <code>PAUSED</code>, or both. Each status can appear only once. The job doesn't stop executions in other statuses, including <code>PAUSING</code>.</p>"""
    qualifier: NotRequired[
        "capo_lambda.types.numeric_latest_published_or_alias_qualifier.NumericLatestPublishedOrAliasQualifier"
    ]
    """<p>The function version whose executions to stop. Specify a version number or <code>$LATEST</code>. For a function that uses Lambda Managed Instances, you can also specify <code>$LATEST.PUBLISHED</code>. You can't specify an alias. If you also specify a version in <code>FunctionName</code>, the two values must match. If you don't specify a version, the job stops the executions of all versions.</p>"""
    started_before: NotRequired[
        "capo_lambda.types.execution_timestamp.ExecutionTimestamp"
    ]
    """<p>Stop only executions that started before this time. The default is the time when Lambda receives the request, so the job doesn't stop executions that start after you call this operation. Specify the time in Unix timestamp format. To allow for clock differences, the value can be up to 15 minutes later than the current time.</p>"""
    stop_reason: NotRequired["capo_lambda.types.stop_reason.StopReason"]
    """<p>A description of why you're stopping the executions. <code>GetDurableExecutionJob</code> returns this value. Lambda doesn't add it to the stopped executions. Don't include sensitive information.</p>"""
    dry_run: NotRequired["capo_lambda.types.boolean.Boolean"]
    """<p>Specifies whether to count the executions that match the filters without stopping them. <code>GetDurableExecutionJob</code> returns the count in <code>ApproximateExecutionsToStopCount</code>. A dry-run job counts toward the same job limits as a job that stops executions. The default value is <code>false</code>. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-dry-run">Preview a stop job with a dry run</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopDurableExecutionsByFunctionRequest) -> dict:
    out: dict = {}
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
    if "stop_reason" in value:
        out["StopReason"] = value["stop_reason"]
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    return out


def deserialize_json(data: dict) -> StopDurableExecutionsByFunctionRequest:
    out: StopDurableExecutionsByFunctionRequest = {}  # type: ignore[typeddict-item]
    if data.get("FunctionName") is not None:
        out["function_name"] = data["FunctionName"]
    else:
        out["function_name"] = ""
    if data.get("ExecutionStatuses") is not None:
        import capo_lambda.types.stop_durable_executions_by_function_status_filter_list

        out["execution_statuses"] = (
            capo_lambda.types.stop_durable_executions_by_function_status_filter_list.deserialize_json(
                data["ExecutionStatuses"]
            )
        )
    else:
        out["execution_statuses"] = []
    if data.get("Qualifier") is not None:
        out["qualifier"] = data["Qualifier"]
    if data.get("StartedBefore") is not None:
        import capo_lambda.types.execution_timestamp

        out["started_before"] = capo_lambda.types.execution_timestamp.deserialize_json(
            data["StartedBefore"]
        )
    if data.get("StopReason") is not None:
        out["stop_reason"] = data["StopReason"]
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    return out
