"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SearchEngagementsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.engagement_search_filter
    import capo_partnercentral_selling.types.engagement_search_keyword
    import capo_partnercentral_selling.types.engagement_search_sort
    import capo_partnercentral_selling.types.group_id
    import capo_partnercentral_selling.types.leads_next_token
    import capo_partnercentral_selling.types.page_size


class SearchEngagementsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog to search. The following values are valid:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    keyword: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_keyword.EngagementSearchKeyword"
    ]
    """<p>An optional free-text query string matched against the engagement title, description, customer company name, and member company names. When provided together with <code>Filter</code> or <code>GroupId</code>, each one narrows the result set.</p>"""
    filter: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_filter.EngagementSearchFilter"
    ]
    """<p>A recursive, structured filter tree. Each node is either a boolean combinator (<code>AndAllFilters</code>, <code>OrAllFilters</code>, or <code>NotFilter</code>) or a leaf predicate (a single comparison such as <code>EqualsTo</code>). When provided together with <code>Keyword</code> or <code>GroupId</code>, each one narrows the result set.</p>"""
    group_id: NotRequired["capo_partnercentral_selling.types.group_id.GroupId"]
    """<p>The identifier of an engagement group that <code>ListEngagementGroups</code> returns. When you specify a group, the operation returns only the engagements that match the criteria that define the group. The group must be active and available to you in the specified catalog. Otherwise, the request fails with a <code>ValidationException</code>.</p>"""
    sort: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_sort.EngagementSearchSort"
    ]
    """<p>Specifies the field and direction used to sort the search results. If you omit this field, results are sorted by creation time, newest first.</p>"""
    max_results: NotRequired["capo_partnercentral_selling.types.page_size.PageSize"]
    """<p>Specifies the maximum number of results to return in a single call. If you omit this value, the operation returns up to 20 results. Use this value to control pagination together with <code>NextToken</code>.</p>"""
    next_token: NotRequired[
        "capo_partnercentral_selling.types.leads_next_token.LeadsNextToken"
    ]
    """<p>A pagination token returned by a previous call. Pass it in a subsequent call to retrieve the next page of results. Omit it on the first call.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SearchEngagementsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "keyword" in value:
        out["Keyword"] = value["keyword"]
    if "filter" in value:
        import capo_partnercentral_selling.types.engagement_search_filter

        out["Filter"] = (
            capo_partnercentral_selling.types.engagement_search_filter.serialize_aws_json_1_0(
                value["filter"]
            )
        )
    if "group_id" in value:
        out["GroupId"] = value["group_id"]
    if "sort" in value:
        import capo_partnercentral_selling.types.engagement_search_sort

        out["Sort"] = (
            capo_partnercentral_selling.types.engagement_search_sort.serialize_aws_json_1_0(
                value["sort"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> SearchEngagementsRequest:
    out: SearchEngagementsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Keyword") is not None:
        out["keyword"] = data["Keyword"]
    if data.get("Filter") is not None:
        import capo_partnercentral_selling.types.engagement_search_filter

        out["filter"] = (
            capo_partnercentral_selling.types.engagement_search_filter.deserialize_aws_json_1_0(
                data["Filter"]
            )
        )
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    if data.get("Sort") is not None:
        import capo_partnercentral_selling.types.engagement_search_sort

        out["sort"] = (
            capo_partnercentral_selling.types.engagement_search_sort.deserialize_aws_json_1_0(
                data["Sort"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: SearchEngagementsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "keyword" in value:
        out["keyword"] = "*** Sensitive Data Redacted ***"
    if "filter" in value:
        import capo_partnercentral_selling.types.engagement_search_filter

        out["filter"] = (
            capo_partnercentral_selling.types.engagement_search_filter.redact_sensitive(
                value["filter"]
            )
        )
    return out
