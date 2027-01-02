"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#SearchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.facets
    import capo_cloudsearch_domain.types.hits
    import capo_cloudsearch_domain.types.search_status
    import capo_cloudsearch_domain.types.stats


class SearchResponse(TypedDict, closed=True):
    status: NotRequired["capo_cloudsearch_domain.types.search_status.SearchStatus"]
    """<p>The status information returned for the search request.</p>"""
    hits: NotRequired["capo_cloudsearch_domain.types.hits.Hits"]
    """<p>The documents that match the search criteria.</p>"""
    facets: NotRequired["capo_cloudsearch_domain.types.facets.Facets"]
    """<p>The requested facet information.</p>"""
    stats: NotRequired["capo_cloudsearch_domain.types.stats.Stats"]
    """<p>The requested field statistics information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchResponse:
    out: SearchResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_cloudsearch_domain.types.search_status

        out["status"] = capo_cloudsearch_domain.types.search_status._deserialize_json(
            data["status"]
        )
    if data.get("hits") is not None:
        import capo_cloudsearch_domain.types.hits

        out["hits"] = capo_cloudsearch_domain.types.hits._deserialize_json(data["hits"])
    if data.get("facets") is not None:
        import capo_cloudsearch_domain.types.facets

        out["facets"] = capo_cloudsearch_domain.types.facets._deserialize_json(
            data["facets"]
        )
    if data.get("stats") is not None:
        import capo_cloudsearch_domain.types.stats

        out["stats"] = capo_cloudsearch_domain.types.stats._deserialize_json(
            data["stats"]
        )
    return out
