"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeImportTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.import_list
    import capo_cloudwatch_logs.types.next_token


class DescribeImportTasksResponse(TypedDict, closed=True):
    imports: NotRequired["capo_cloudwatch_logs.types.import_list.ImportList"]
    """<p>The list of import tasks that match the request filters.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of results. Not present if there are no additional results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeImportTasksResponse:
    out: DescribeImportTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("imports") is not None:
        import capo_cloudwatch_logs.types.import_list

        out["imports"] = (
            capo_cloudwatch_logs.types.import_list._deserialize_aws_json_1_1(
                data["imports"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
