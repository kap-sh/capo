"""Generated from Smithy shape ``com.amazonaws.rum#QueryFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.query_filter_key
    import capo_rum.types.query_filter_value_list


class QueryFilter(TypedDict, closed=True):
    name: NotRequired["capo_rum.types.query_filter_key.QueryFilterKey"]
    """<p>The name of a key to search for. The filter returns only the events that match the <code>Name</code> and <code>Values</code> that you specify. </p> <p>Valid values for <code>Name</code> are <code>Browser</code> | <code>Device</code> | <code>Country</code> | <code>Page</code> | <code>OS</code> | <code>EventType</code> | <code>Invert</code> </p>"""
    values: NotRequired["capo_rum.types.query_filter_value_list.QueryFilterValueList"]
    """<p>The values of the <code>Name</code> that are to be be included in the returned results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QueryFilter) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "values" in value:
        import capo_rum.types.query_filter_value_list

        out["Values"] = capo_rum.types.query_filter_value_list._serialize_json(
            value["values"]
        )
    return out
