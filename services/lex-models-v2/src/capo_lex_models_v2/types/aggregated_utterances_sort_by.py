"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AggregatedUtterancesSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.aggregated_utterances_sort_attribute
    import capo_lex_models_v2.types.sort_order


class AggregatedUtterancesSortBy(TypedDict, closed=True):
    attribute: "capo_lex_models_v2.types.aggregated_utterances_sort_attribute.AggregatedUtterancesSortAttribute"
    """<p>The utterance attribute to sort by.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>Specifies whether to sort the aggregated utterances in ascending or descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AggregatedUtterancesSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.aggregated_utterances_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.aggregated_utterances_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
