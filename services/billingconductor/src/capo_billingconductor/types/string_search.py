"""Generated from Smithy shape ``com.amazonaws.billingconductor#StringSearch``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.search_option
    import capo_billingconductor.types.search_value


class StringSearch(TypedDict, closed=True):
    search_option: "capo_billingconductor.types.search_option.SearchOption"
    """<p> The search option to be applied when performing the string search. </p>"""
    search_value: "capo_billingconductor.types.search_value.SearchValue"
    """<p> The value to search for within the specified string field. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StringSearch) -> dict:
    out: dict = {}
    import capo_billingconductor.types.search_option

    out["SearchOption"] = capo_billingconductor.types.search_option._serialize_json(
        value["search_option"]
    )
    out["SearchValue"] = value["search_value"]
    return out
