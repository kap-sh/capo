"""Generated from Smithy shape ``com.amazonaws.health#DescribeTagsForOrganizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.describe_tags_for_organization_filter
    import capo_health.types.max_results_lower_range
    import capo_health.types.next_token


class DescribeTagsForOrganizationRequest(TypedDict, closed=True):
    filter: NotRequired[
        "capo_health.types.describe_tags_for_organization_filter.DescribeTagsForOrganizationFilter"
    ]
    """<p>Values to narrow the results returned.</p>"""
    next_token: NotRequired["capo_health.types.next_token.nextToken"]
    """<p>If the results of a search are large, only a portion of the results are returned, and a <code>nextToken</code> pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value.</p>"""
    max_results: NotRequired[
        "capo_health.types.max_results_lower_range.maxResultsLowerRange"
    ]
    """<p>The maximum number of items to return in one batch, between 10 and 100, inclusive.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeTagsForOrganizationRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_health.types.describe_tags_for_organization_filter

        out["filter"] = (
            capo_health.types.describe_tags_for_organization_filter._serialize_aws_json_1_1(
                value["filter"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeTagsForOrganizationRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_health.types.describe_tags_for_organization_filter

        out["filter"] = (
            capo_health.types.describe_tags_for_organization_filter._serialize_cbor(
                value["filter"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
