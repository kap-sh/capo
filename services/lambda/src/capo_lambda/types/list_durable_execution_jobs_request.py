"""Generated from Smithy shape ``com.amazonaws.lambda#ListDurableExecutionJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.boolean
    import capo_lambda.types.durable_execution_job_status_list
    import capo_lambda.types.durable_execution_job_type
    import capo_lambda.types.job_list_max_items
    import capo_lambda.types.namespaced_function_name
    import capo_lambda.types.numeric_latest_published_or_alias_qualifier
    import capo_lambda.types.string


class ListDurableExecutionJobsRequest(TypedDict, closed=True):
    function_name: "capo_lambda.types.namespaced_function_name.NamespacedFunctionName"
    """<p>The name or ARN of the Lambda durable function. You can specify the function in one of the following formats:</p> <ul> <li> <p>Function name, such as <code>my-function</code> or <code>my-function:1</code> with a version.</p> </li> <li> <p>Function ARN, such as <code>arn:aws:lambda:us-west-2:123456789012:function:my-function</code>.</p> </li> <li> <p>Partial ARN, such as <code>123456789012:function:my-function</code>.</p> </li> </ul> <p>You can append a version number or <code>$LATEST</code> to any of the formats. For a function that uses Lambda Managed Instances, you can also append <code>$LATEST.PUBLISHED</code>. You can't specify an alias. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.</p>"""
    qualifier: NotRequired[
        "capo_lambda.types.numeric_latest_published_or_alias_qualifier.NumericLatestPublishedOrAliasQualifier"
    ]
    """<p>Return only the jobs that you started for this function version. Specify a version number or <code>$LATEST</code>. For a function that uses Lambda Managed Instances, you can also specify <code>$LATEST.PUBLISHED</code>. You can't specify an alias. If you also specify a version in <code>FunctionName</code>, the two values must match.</p>"""
    job_statuses: NotRequired[
        "capo_lambda.types.durable_execution_job_status_list.DurableExecutionJobStatusList"
    ]
    """<p>Return only the jobs that have one of these statuses. Each status can appear only once. Specify any of the following values:</p> <ul> <li> <p> <code>IN_PROGRESS</code> – The job is running. A job is active while its status is <code>IN_PROGRESS</code> or <code>CANCELLING</code>.</p> </li> <li> <p> <code>CANCELLING</code> – A <code>CancelDurableExecutionJob</code> request is cancelling the job. The job then changes to <code>CANCELLED</code>, or to <code>COMPLETED</code>, <code>FAILED</code>, or <code>TIMED_OUT</code> if it finishes before Lambda processes the cancellation.</p> </li> <li> <p> <code>CANCELLED</code> – A <code>CancelDurableExecutionJob</code> request cancelled the job.</p> </li> <li> <p> <code>COMPLETED</code> – The job processed every matching execution that it found.</p> </li> <li> <p> <code>FAILED</code> – The job failed. For details, see <code>FailureReason</code> in the <code>GetDurableExecutionJob</code> response.</p> </li> <li> <p> <code>TIMED_OUT</code> – The job didn't finish within 12 hours.</p> </li> </ul>"""
    job_type: NotRequired[
        "capo_lambda.types.durable_execution_job_type.DurableExecutionJobType"
    ]
    """<p>Return only the jobs of this type.</p>"""
    dry_run: NotRequired["capo_lambda.types.boolean.Boolean"]
    """<p>Specifies whether to return only dry-run jobs (<code>true</code>) or only jobs that stop executions (<code>false</code>). If you don't specify this parameter, the response includes both.</p>"""
    marker: NotRequired["capo_lambda.types.string.String"]
    """<p>Specify the pagination token that's returned by a previous request to retrieve the next page of results. Use the same <code>FunctionName</code>, <code>Qualifier</code>, and filters as the previous request. A pagination token expires after 24 hours.</p>"""
    max_items: NotRequired["capo_lambda.types.job_list_max_items.JobListMaxItems"]
    """<p>The maximum number of jobs to return (1-1000). The default is 100.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDurableExecutionJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDurableExecutionJobsRequest:
    out: ListDurableExecutionJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("FunctionName") is not None:
        out["function_name"] = data["FunctionName"]
    else:
        out["function_name"] = ""
    if data.get("Qualifier") is not None:
        out["qualifier"] = data["Qualifier"]
    if data.get("JobStatuses") is not None:
        import capo_lambda.types.durable_execution_job_status_list

        out["job_statuses"] = (
            capo_lambda.types.durable_execution_job_status_list.deserialize_json(
                data["JobStatuses"]
            )
        )
    if data.get("JobType") is not None:
        import capo_lambda.types.durable_execution_job_type

        out["job_type"] = capo_lambda.types.durable_execution_job_type.deserialize_json(
            data["JobType"]
        )
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("MaxItems") is not None:
        out["max_items"] = data["MaxItems"]
    return out
