"""Generated from Smithy shape ``com.amazonaws.deadline#SearchWorkersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_ids
    import capo_deadline.types.integer
    import capo_deadline.types.search_grouped_filter_expressions
    import capo_deadline.types.search_sort_expressions


class SearchWorkersRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID in the workers search."""
    filter_expressions: NotRequired[
        "capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions"
    ]
    """The search terms for a resource."""
    sort_expressions: NotRequired[
        "capo_deadline.types.search_sort_expressions.SearchSortExpressions"
    ]
    """The search terms for a resource."""
    item_offset: "capo_deadline.types.integer.Integer"
    """The offset for the search results."""
    page_size: NotRequired["capo_deadline.types.integer.Integer"]
    """Specifies the number of results to return."""
    fleet_ids: "capo_deadline.types.fleet_ids.FleetIds"
    """The fleet ID of the workers to search for."""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchWorkersRequest) -> dict:
    out: dict = {}
    if "filter_expressions" in value:
        import capo_deadline.types.search_grouped_filter_expressions

        out["filterExpressions"] = (
            capo_deadline.types.search_grouped_filter_expressions._serialize_json(
                value["filter_expressions"]
            )
        )
    if "sort_expressions" in value:
        import capo_deadline.types.search_sort_expressions

        out["sortExpressions"] = (
            capo_deadline.types.search_sort_expressions._serialize_json(
                value["sort_expressions"]
            )
        )
    out["itemOffset"] = value["item_offset"]
    if "page_size" in value:
        out["pageSize"] = value["page_size"]
    import capo_deadline.types.fleet_ids

    out["fleetIds"] = capo_deadline.types.fleet_ids._serialize_json(value["fleet_ids"])
    return out
