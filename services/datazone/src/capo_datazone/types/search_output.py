"""Generated from Smithy shape ``com.amazonaws.datazone#SearchOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.pagination_token
    import capo_datazone.types.search_inventory_result_items


class SearchOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_datazone.types.search_inventory_result_items.SearchInventoryResultItems"
    ]
    """<p>The results of the <code>Search</code> action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of results is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of results, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>Search</code> to list the next set of results.</p>"""
    total_match_count: NotRequired["int"]
    """<p>Total number of search results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchOutput:
    out: SearchOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.search_inventory_result_items

        out["items"] = (
            capo_datazone.types.search_inventory_result_items._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("totalMatchCount") is not None:
        out["total_match_count"] = data["totalMatchCount"]
    return out


def _redact_sensitive(value: SearchOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_datazone.types.search_inventory_result_items

        out["items"] = (
            capo_datazone.types.search_inventory_result_items._redact_sensitive(
                value["items"]
            )
        )
    return out
