"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListDependenciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.query_granularity


class ListDependenciesRequest(TypedDict, closed=True):
    service_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    query_range_start_time: NotRequired["datetime.datetime"]
    """<p>The start time for the dependency query range.</p>"""
    query_range_end_time: NotRequired["datetime.datetime"]
    """<p>The end time for the dependency query range.</p>"""
    query_range_granularity: NotRequired[
        "capo_resiliencehubv2.types.query_granularity.QueryGranularity"
    ]
    """<p>The granularity for the dependency query range.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListDependenciesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDependenciesRequest:
    out: ListDependenciesRequest = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("queryRangeStartTime") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["query_range_start_time"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["queryRangeStartTime"]
            )
        )
    if data.get("queryRangeEndTime") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["query_range_end_time"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["queryRangeEndTime"]
            )
        )
    if data.get("queryRangeGranularity") is not None:
        import capo_resiliencehubv2.types.query_granularity

        out["query_range_granularity"] = (
            capo_resiliencehubv2.types.query_granularity.deserialize_json(
                data["queryRangeGranularity"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
