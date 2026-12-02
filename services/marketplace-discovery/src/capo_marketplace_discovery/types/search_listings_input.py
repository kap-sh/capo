"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SearchListingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.max_results
    import capo_marketplace_discovery.types.next_token
    import capo_marketplace_discovery.types.search_filter_list
    import capo_marketplace_discovery.types.search_listings_sort_by
    import capo_marketplace_discovery.types.search_listings_sort_order
    import capo_marketplace_discovery.types.search_text


class SearchListingsInput(TypedDict, closed=True):
    locale: NotRequired["capo_marketplace_discovery.types.locale.Locale"]
    """<p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>"""
    search_text: NotRequired["capo_marketplace_discovery.types.search_text.SearchText"]
    """<p>The search query text to find relevant listings.</p>"""
    filters: NotRequired[
        "capo_marketplace_discovery.types.search_filter_list.SearchFilterList"
    ]
    """<p>Filters to narrow search results. A result must match every filter. Within one filter, a result matches if it has any of the values.</p>"""
    max_results: NotRequired["capo_marketplace_discovery.types.max_results.MaxResults"]
    """<p>The maximum number of listings to return in each call. If you omit this field, the default is 25. Use <code>nextToken</code> to retrieve the next page.</p>"""
    sort_by: NotRequired[
        "capo_marketplace_discovery.types.search_listings_sort_by.SearchListingsSortBy"
    ]
    """<p>The field to sort results by. If you do not specify a value, the service sorts by <code>RELEVANCE</code>. This field has one of the following values:</p> <dl> <dt>AVERAGE_CUSTOMER_RATING</dt> <dd> <p>Sorts by average customer rating.</p> </dd> <dt>RELEVANCE</dt> <dd> <p>Sorts by relevance to the search query.</p> </dd> </dl>"""
    sort_order: NotRequired[
        "capo_marketplace_discovery.types.search_listings_sort_order.SearchListingsSortOrder"
    ]
    """<p>The sort direction. If you do not specify a value, the service sorts in <code>DESCENDING</code> order. This field has one of the following values:</p> <dl> <dt>ASCENDING</dt> <dd> <p>Sorts from lowest to highest.</p> </dd> <dt>DESCENDING</dt> <dd> <p>Sorts from highest to lowest.</p> </dd> </dl>"""
    next_token: NotRequired["capo_marketplace_discovery.types.next_token.NextToken"]
    """<p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchListingsInput) -> dict:
    out: dict = {}
    if "locale" in value:
        out["locale"] = value["locale"]
    if "search_text" in value:
        out["searchText"] = value["search_text"]
    if "filters" in value:
        import capo_marketplace_discovery.types.search_filter_list

        out["filters"] = (
            capo_marketplace_discovery.types.search_filter_list.serialize_json(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "sort_by" in value:
        import capo_marketplace_discovery.types.search_listings_sort_by

        out["sortBy"] = (
            capo_marketplace_discovery.types.search_listings_sort_by.serialize_json(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_marketplace_discovery.types.search_listings_sort_order

        out["sortOrder"] = (
            capo_marketplace_discovery.types.search_listings_sort_order.serialize_json(
                value["sort_order"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchListingsInput:
    out: SearchListingsInput = {}  # type: ignore[typeddict-item]
    if data.get("locale") is not None:
        out["locale"] = data["locale"]
    if data.get("searchText") is not None:
        out["search_text"] = data["searchText"]
    if data.get("filters") is not None:
        import capo_marketplace_discovery.types.search_filter_list

        out["filters"] = (
            capo_marketplace_discovery.types.search_filter_list.deserialize_json(
                data["filters"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("sortBy") is not None:
        import capo_marketplace_discovery.types.search_listings_sort_by

        out["sort_by"] = (
            capo_marketplace_discovery.types.search_listings_sort_by.deserialize_json(
                data["sortBy"]
            )
        )
    if data.get("sortOrder") is not None:
        import capo_marketplace_discovery.types.search_listings_sort_order

        out["sort_order"] = (
            capo_marketplace_discovery.types.search_listings_sort_order.deserialize_json(
                data["sortOrder"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
