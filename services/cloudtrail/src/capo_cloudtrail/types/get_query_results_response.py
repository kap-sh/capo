"""Generated from Smithy shape ``com.amazonaws.cloudtrail#GetQueryResultsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.error_message
    import capo_cloudtrail.types.pagination_token
    import capo_cloudtrail.types.query_result_rows
    import capo_cloudtrail.types.query_statistics
    import capo_cloudtrail.types.query_status


class GetQueryResultsResponse(TypedDict, closed=True):
    query_status: NotRequired["capo_cloudtrail.types.query_status.QueryStatus"]
    """<p>The status of the query. Values include <code>QUEUED</code>, <code>RUNNING</code>, <code>FINISHED</code>, <code>FAILED</code>, <code>TIMED_OUT</code>, or <code>CANCELLED</code>.</p>"""
    query_statistics: NotRequired[
        "capo_cloudtrail.types.query_statistics.QueryStatistics"
    ]
    """<p>Shows the count of query results.</p>"""
    query_result_rows: NotRequired[
        "capo_cloudtrail.types.query_result_rows.QueryResultRows"
    ]
    """<p>Contains the individual event results of the query.</p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p>A token you can use to get the next page of query results.</p>"""
    error_message: NotRequired["capo_cloudtrail.types.error_message.ErrorMessage"]
    """<p>The error message returned if a query failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetQueryResultsResponse:
    out: GetQueryResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("QueryStatus") is not None:
        import capo_cloudtrail.types.query_status

        out["query_status"] = (
            capo_cloudtrail.types.query_status._deserialize_aws_json_1_1(
                data["QueryStatus"]
            )
        )
    if data.get("QueryStatistics") is not None:
        import capo_cloudtrail.types.query_statistics

        out["query_statistics"] = (
            capo_cloudtrail.types.query_statistics._deserialize_aws_json_1_1(
                data["QueryStatistics"]
            )
        )
    if data.get("QueryResultRows") is not None:
        import capo_cloudtrail.types.query_result_rows

        out["query_result_rows"] = (
            capo_cloudtrail.types.query_result_rows._deserialize_aws_json_1_1(
                data["QueryResultRows"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
