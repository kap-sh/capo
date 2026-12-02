"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SearchFacetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.next_token
    import capo_marketplace_discovery.types.non_negative_count
    import capo_marketplace_discovery.types.type_to_facet_map


class SearchFacetsOutput(TypedDict, closed=True):
    total_results: (
        "capo_marketplace_discovery.types.non_negative_count.NonNegativeCount"
    )
    """<p>The total number of listings matching the search criteria.</p>"""
    listing_facets: "capo_marketplace_discovery.types.type_to_facet_map.TypeToFacetMap"
    """<p>A map of facet types to their corresponding facet values. Each facet value includes a display name, internal value, and count of matching listings.</p>"""
    next_token: NotRequired["capo_marketplace_discovery.types.next_token.NextToken"]
    """<p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchFacetsOutput) -> dict:
    out: dict = {}
    out["totalResults"] = value["total_results"]
    import capo_marketplace_discovery.types.type_to_facet_map

    out["listingFacets"] = (
        capo_marketplace_discovery.types.type_to_facet_map.serialize_json(
            value["listing_facets"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchFacetsOutput:
    out: SearchFacetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("totalResults") is not None:
        out["total_results"] = data["totalResults"]
    else:
        out["total_results"] = 0
    if data.get("listingFacets") is not None:
        import capo_marketplace_discovery.types.type_to_facet_map

        out["listing_facets"] = (
            capo_marketplace_discovery.types.type_to_facet_map.deserialize_json(
                data["listingFacets"]
            )
        )
    else:
        out["listing_facets"] = {}
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
