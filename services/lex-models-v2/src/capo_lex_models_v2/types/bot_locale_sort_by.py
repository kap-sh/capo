"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotLocaleSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_locale_sort_attribute
    import capo_lex_models_v2.types.sort_order


class BotLocaleSortBy(TypedDict, closed=True):
    attribute: (
        "capo_lex_models_v2.types.bot_locale_sort_attribute.BotLocaleSortAttribute"
    )
    """<p>The bot locale attribute to sort by.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>Specifies whether to sort the bot locales in ascending or descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BotLocaleSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.bot_locale_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.bot_locale_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
