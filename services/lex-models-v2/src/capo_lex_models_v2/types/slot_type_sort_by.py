"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotTypeSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.slot_type_sort_attribute
    import capo_lex_models_v2.types.sort_order


class SlotTypeSortBy(TypedDict, closed=True):
    attribute: "capo_lex_models_v2.types.slot_type_sort_attribute.SlotTypeSortAttribute"
    """<p>The attribute to use to sort the list of slot types.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>The order to sort the list. You can say ascending or descending.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SlotTypeSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.slot_type_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.slot_type_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
