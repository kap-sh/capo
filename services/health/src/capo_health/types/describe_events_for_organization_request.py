"""Generated from Smithy shape ``com.amazonaws.health#DescribeEventsForOrganizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.locale
    import capo_health.types.max_results_lower_range
    import capo_health.types.next_token
    import capo_health.types.organization_event_filter


class DescribeEventsForOrganizationRequest(TypedDict, closed=True):
    filter: NotRequired[
        "capo_health.types.organization_event_filter.OrganizationEventFilter"
    ]
    """<p>Values to narrow the results returned.</p>"""
    next_token: NotRequired["capo_health.types.next_token.nextToken"]
    """<p>If the results of a search are large, only a portion of the results are returned, and a <code>nextToken</code> pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value.</p>"""
    max_results: NotRequired[
        "capo_health.types.max_results_lower_range.maxResultsLowerRange"
    ]
    """<p>The maximum number of items to return in one batch, between 1 and 100, inclusive.</p>"""
    locale: NotRequired["capo_health.types.locale.locale"]
    """<p>The locale (language) to return information in. English (en) is the default and the only supported value at this time.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeEventsForOrganizationRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_health.types.organization_event_filter

        out["filter"] = (
            capo_health.types.organization_event_filter._serialize_aws_json_1_1(
                value["filter"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "locale" in value:
        out["locale"] = value["locale"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeEventsForOrganizationRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_health.types.organization_event_filter

        out["filter"] = capo_health.types.organization_event_filter._serialize_cbor(
            value["filter"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "locale" in value:
        out["locale"] = value["locale"]
    return out
