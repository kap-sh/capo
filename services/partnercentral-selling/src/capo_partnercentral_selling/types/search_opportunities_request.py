"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SearchOpportunitiesRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.opportunity_search_filter
    import capo_partnercentral_selling.types.opportunity_search_sort
    import capo_partnercentral_selling.types.page_size
    import capo_partnercentral_selling.types.search_keyword


class SearchOpportunitiesRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog in which you run the search. Use <code>AWS</code> to search production opportunities, or use <code>Sandbox</code> to search opportunities in a testing environment.</p>"""
    max_results: NotRequired["capo_partnercentral_selling.types.page_size.PageSize"]
    """<p>The maximum number of results to return in a single call. Use this value to control pagination together with <code>NextToken</code>. If you omit this parameter, the service applies a default page size and returns the remaining results on subsequent pages.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token returned by a previous call. Pass it in a subsequent call to retrieve the next page of results. Omit it on the first call.</p>"""
    keyword: NotRequired[
        "capo_partnercentral_selling.types.search_keyword.SearchKeyword"
    ]
    """<p>An optional free-text query string matched against opportunity fields. When provided together with <code>Filter</code>, both narrow the result set.</p>"""
    filter: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_filter.OpportunitySearchFilter"
    ]
    """<p>A recursive, structured filter tree. Each node is either a boolean combinator (<code>AndAllFilters</code>, <code>OrAllFilters</code>, or <code>NotFilter</code>) or a leaf predicate (a single comparison such as <code>EqualsTo</code>). When provided together with <code>Keyword</code>, both narrow the result set.</p>"""
    sort: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_sort.OpportunitySearchSort"
    ]
    """<p>Specifies the field and direction used to sort the search results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SearchOpportunitiesRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "keyword" in value:
        out["Keyword"] = value["keyword"]
    if "filter" in value:
        import capo_partnercentral_selling.types.opportunity_search_filter

        out["Filter"] = (
            capo_partnercentral_selling.types.opportunity_search_filter.serialize_aws_json_1_0(
                value["filter"]
            )
        )
    if "sort" in value:
        import capo_partnercentral_selling.types.opportunity_search_sort

        out["Sort"] = (
            capo_partnercentral_selling.types.opportunity_search_sort.serialize_aws_json_1_0(
                value["sort"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> SearchOpportunitiesRequest:
    out: SearchOpportunitiesRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Keyword") is not None:
        out["keyword"] = data["Keyword"]
    if data.get("Filter") is not None:
        import capo_partnercentral_selling.types.opportunity_search_filter

        out["filter"] = (
            capo_partnercentral_selling.types.opportunity_search_filter.deserialize_aws_json_1_0(
                data["Filter"]
            )
        )
    if data.get("Sort") is not None:
        import capo_partnercentral_selling.types.opportunity_search_sort

        out["sort"] = (
            capo_partnercentral_selling.types.opportunity_search_sort.deserialize_aws_json_1_0(
                data["Sort"]
            )
        )
    return out


def redact_sensitive(value: SearchOpportunitiesRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "keyword" in value:
        out["keyword"] = "*** Sensitive Data Redacted ***"
    if "filter" in value:
        import capo_partnercentral_selling.types.opportunity_search_filter

        out["filter"] = (
            capo_partnercentral_selling.types.opportunity_search_filter.redact_sensitive(
                value["filter"]
            )
        )
    return out
