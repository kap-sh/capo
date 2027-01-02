"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BuiltInIntentSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.built_in_intent_sort_attribute
    import capo_lex_models_v2.types.sort_order


class BuiltInIntentSortBy(TypedDict, closed=True):
    attribute: "capo_lex_models_v2.types.built_in_intent_sort_attribute.BuiltInIntentSortAttribute"
    """<p>The attribute to use to sort the list of built-in intents.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>The order to sort the list. You can specify ascending or descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BuiltInIntentSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.built_in_intent_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.built_in_intent_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
