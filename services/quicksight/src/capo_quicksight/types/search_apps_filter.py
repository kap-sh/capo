"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchAppsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.filter_operator
    import capo_quicksight.types.search_apps_filter_name


class SearchAppsFilter(TypedDict, closed=True):
    name: "capo_quicksight.types.search_apps_filter_name.SearchAppsFilterName"
    """<p>The name of the filter attribute.</p>"""
    operator: "capo_quicksight.types.filter_operator.FilterOperator"
    """<p>The comparison operator for the filter.</p>"""
    value: "str"
    """<p>The value to filter on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchAppsFilter) -> dict:
    out: dict = {}
    import capo_quicksight.types.search_apps_filter_name

    out["Name"] = capo_quicksight.types.search_apps_filter_name._serialize_json(
        value["name"]
    )
    import capo_quicksight.types.filter_operator

    out["Operator"] = capo_quicksight.types.filter_operator._serialize_json(
        value["operator"]
    )
    out["Value"] = value["value"]
    return out
