"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeExportTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.describe_limit
    import capo_cloudwatch_logs.types.export_task_id
    import capo_cloudwatch_logs.types.export_task_status_code
    import capo_cloudwatch_logs.types.next_token


class DescribeExportTasksRequest(TypedDict, closed=True):
    task_id: NotRequired["capo_cloudwatch_logs.types.export_task_id.ExportTaskId"]
    """<p>The ID of the export task. Specifying a task ID filters the results to one or zero export tasks.</p>"""
    status_code: NotRequired[
        "capo_cloudwatch_logs.types.export_task_status_code.ExportTaskStatusCode"
    ]
    """<p>The status code of the export task. Specifying a status code filters the results to zero or more export tasks.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    limit: NotRequired["capo_cloudwatch_logs.types.describe_limit.DescribeLimit"]
    """<p>The maximum number of items returned. If you don't specify a value, the default is up to 50 items.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeExportTasksRequest) -> dict:
    out: dict = {}
    if "task_id" in value:
        out["taskId"] = value["task_id"]
    if "status_code" in value:
        import capo_cloudwatch_logs.types.export_task_status_code

        out["statusCode"] = (
            capo_cloudwatch_logs.types.export_task_status_code._serialize_aws_json_1_1(
                value["status_code"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "limit" in value:
        out["limit"] = value["limit"]
    return out
