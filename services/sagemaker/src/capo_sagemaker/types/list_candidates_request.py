"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListCandidatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_arn
    import capo_sagemaker.types.leaderboard_candidate_filters
    import capo_sagemaker.types.leaderboard_max_results
    import capo_sagemaker.types.leaderboard_sort_by
    import capo_sagemaker.types.leaderboard_sort_metric
    import capo_sagemaker.types.leaderboard_sort_order
    import capo_sagemaker.types.next_token


class ListCandidatesRequest(TypedDict, closed=True):
    leaderboard_arn: NotRequired["capo_sagemaker.types.leaderboard_arn.LeaderboardArn"]
    """<p>The Amazon Resource Name (ARN) of the leaderboard.</p>"""
    filters: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_filters.LeaderboardCandidateFilters"
    ]
    """<p>Filters that return only the candidates that match all of the filter values that you specify.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.leaderboard_sort_by.LeaderboardSortBy"]
    """<p>The field to sort the candidates by. If you specify <code>METRIC</code>, you must also specify <code>SortMetric</code>. If you don't specify <code>SortBy</code>, the candidates are sorted by <code>CandidateId</code>.</p>"""
    sort_metric: NotRequired[
        "capo_sagemaker.types.leaderboard_sort_metric.LeaderboardSortMetric"
    ]
    """<p>The metric to sort the candidates by. Required when <code>SortBy</code> is <code>METRIC</code>. The response includes only the candidates whose most recent evaluation run reports this metric.</p>"""
    sort_order: NotRequired[
        "capo_sagemaker.types.leaderboard_sort_order.LeaderboardSortOrder"
    ]
    """<p>The sort order. The default is <code>DESCENDING</code>.</p>"""
    max_results: NotRequired[
        "capo_sagemaker.types.leaderboard_max_results.LeaderboardMaxResults"
    ]
    """<p>The maximum number of candidates to return in the response. The default is 20.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the result of the previous <code>ListCandidates</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of candidates, use the token in the next request. Use the same <code>Filters</code>, <code>SortBy</code>, <code>SortMetric</code>, and <code>SortOrder</code> as in the previous request. Otherwise, <code>ListCandidates</code> returns a <code>ValidationException</code> error.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListCandidatesRequest) -> dict:
    out: dict = {}
    if "leaderboard_arn" in value:
        out["LeaderboardArn"] = value["leaderboard_arn"]
    if "filters" in value:
        import capo_sagemaker.types.leaderboard_candidate_filters

        out["Filters"] = (
            capo_sagemaker.types.leaderboard_candidate_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.leaderboard_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.leaderboard_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_metric" in value:
        import capo_sagemaker.types.leaderboard_sort_metric

        out["SortMetric"] = (
            capo_sagemaker.types.leaderboard_sort_metric._serialize_aws_json_1_1(
                value["sort_metric"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.leaderboard_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.leaderboard_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
