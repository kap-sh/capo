"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BuiltInSlotTypeSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.built_in_slot_type_sort_attribute
    import capo_lex_models_v2.types.sort_order


class BuiltInSlotTypeSortBy(TypedDict, closed=True):
    attribute: "capo_lex_models_v2.types.built_in_slot_type_sort_attribute.BuiltInSlotTypeSortAttribute"
    """<p>The attribute to use to sort the list of built-in intents.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>The order to sort the list. You can choose ascending or descending.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BuiltInSlotTypeSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.built_in_slot_type_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.built_in_slot_type_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
