"""Generated from Smithy shape ``com.amazonaws.quicksight#SpaceQuicksightSearchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.space_quick_sight_search_filter_name
    import capo_quicksight.types.space_search_operator


class SpaceQuicksightSearchFilter(TypedDict, closed=True):
    name: "capo_quicksight.types.space_quick_sight_search_filter_name.SpaceQuickSightSearchFilterName"
    """<p>The name of the filter field to use.</p>"""
    operator: "capo_quicksight.types.space_search_operator.SpaceSearchOperator"
    """<p>The comparison operator to use for the filter.</p>"""
    value: "str"
    """<p>The value to use for the filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SpaceQuicksightSearchFilter) -> dict:
    out: dict = {}
    import capo_quicksight.types.space_quick_sight_search_filter_name

    out["name"] = (
        capo_quicksight.types.space_quick_sight_search_filter_name._serialize_json(
            value["name"]
        )
    )
    import capo_quicksight.types.space_search_operator

    out["operator"] = capo_quicksight.types.space_search_operator._serialize_json(
        value["operator"]
    )
    out["value"] = value["value"]
    return out
