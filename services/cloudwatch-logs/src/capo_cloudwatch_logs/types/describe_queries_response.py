"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeQueriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.next_token
    import capo_cloudwatch_logs.types.query_info_list


class DescribeQueriesResponse(TypedDict, closed=True):
    queries: NotRequired["capo_cloudwatch_logs.types.query_info_list.QueryInfoList"]
    """<p>The list of queries that match the request.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeQueriesResponse:
    out: DescribeQueriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("queries") is not None:
        import capo_cloudwatch_logs.types.query_info_list

        out["queries"] = (
            capo_cloudwatch_logs.types.query_info_list._deserialize_aws_json_1_1(
                data["queries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
