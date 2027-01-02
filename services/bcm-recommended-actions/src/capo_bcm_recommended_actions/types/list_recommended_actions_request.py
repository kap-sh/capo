"""Generated from Smithy shape ``com.amazonaws.bcmrecommendedactions#ListRecommendedActionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_recommended_actions.types.max_results
    import capo_bcm_recommended_actions.types.next_token
    import capo_bcm_recommended_actions.types.request_filter


class ListRecommendedActionsRequest(TypedDict, closed=True):
    filter: NotRequired[
        "capo_bcm_recommended_actions.types.request_filter.RequestFilter"
    ]
    """<p>The criteria that you want all returned recommended actions to match.</p>"""
    max_results: NotRequired[
        "capo_bcm_recommended_actions.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return in the response.</p>"""
    next_token: NotRequired["capo_bcm_recommended_actions.types.next_token.NextToken"]
    """<p>The pagination token that indicates the next set of results that you want to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListRecommendedActionsRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_bcm_recommended_actions.types.request_filter

        out["filter"] = (
            capo_bcm_recommended_actions.types.request_filter._serialize_aws_json_1_0(
                value["filter"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
