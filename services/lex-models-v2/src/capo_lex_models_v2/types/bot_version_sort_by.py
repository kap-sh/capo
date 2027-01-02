"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotVersionSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version_sort_attribute
    import capo_lex_models_v2.types.sort_order


class BotVersionSortBy(TypedDict, closed=True):
    attribute: (
        "capo_lex_models_v2.types.bot_version_sort_attribute.BotVersionSortAttribute"
    )
    """<p>The attribute to use to sort the list of versions.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>The order to sort the list. You can specify ascending or descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BotVersionSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.bot_version_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.bot_version_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
