"""Generated from Smithy shape ``com.amazonaws.glue#ListDataQualityStatisticAnnotationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string
    import capo_glue.types.page_size
    import capo_glue.types.pagination_token
    import capo_glue.types.timestamp_filter


class ListDataQualityStatisticAnnotationsRequest(TypedDict, closed=True):
    statistic_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Statistic ID.</p>"""
    profile_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Profile ID.</p>"""
    timestamp_filter: NotRequired["capo_glue.types.timestamp_filter.TimestampFilter"]
    """<p>A timestamp filter.</p>"""
    max_results: NotRequired["capo_glue.types.page_size.PageSize"]
    """<p>The maximum number of results to return in this request.</p>"""
    next_token: NotRequired["capo_glue.types.pagination_token.PaginationToken"]
    """<p>A pagination token to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListDataQualityStatisticAnnotationsRequest) -> dict:
    out: dict = {}
    if "statistic_id" in value:
        out["StatisticId"] = value["statistic_id"]
    if "profile_id" in value:
        out["ProfileId"] = value["profile_id"]
    if "timestamp_filter" in value:
        import capo_glue.types.timestamp_filter

        out["TimestampFilter"] = (
            capo_glue.types.timestamp_filter._serialize_aws_json_1_1(
                value["timestamp_filter"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
