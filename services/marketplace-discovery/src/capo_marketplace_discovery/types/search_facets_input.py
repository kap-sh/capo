"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SearchFacetsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.facet_type_list
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.next_token
    import capo_marketplace_discovery.types.search_filter_list
    import capo_marketplace_discovery.types.search_text


class SearchFacetsInput(TypedDict, closed=True):
    locale: NotRequired["capo_marketplace_discovery.types.locale.Locale"]
    """<p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>"""
    search_text: NotRequired["capo_marketplace_discovery.types.search_text.SearchText"]
    """<p>The search query text to filter listings before retrieving facets.</p>"""
    filters: NotRequired[
        "capo_marketplace_discovery.types.search_filter_list.SearchFilterList"
    ]
    """<p>Filters to apply before retrieving facets. A result must match every filter. Within one filter, a result matches if it has any of the values.</p>"""
    facet_types: NotRequired[
        "capo_marketplace_discovery.types.facet_type_list.FacetTypeList"
    ]
    """<p>The facet types to retrieve. If you omit this field or leave it empty, the service returns all available facets.</p>"""
    next_token: NotRequired["capo_marketplace_discovery.types.next_token.NextToken"]
    """<p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchFacetsInput) -> dict:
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
    if "facet_types" in value:
        import capo_marketplace_discovery.types.facet_type_list

        out["facetTypes"] = (
            capo_marketplace_discovery.types.facet_type_list.serialize_json(
                value["facet_types"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchFacetsInput:
    out: SearchFacetsInput = {}  # type: ignore[typeddict-item]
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
    if data.get("facetTypes") is not None:
        import capo_marketplace_discovery.types.facet_type_list

        out["facet_types"] = (
            capo_marketplace_discovery.types.facet_type_list.deserialize_json(
                data["facetTypes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
