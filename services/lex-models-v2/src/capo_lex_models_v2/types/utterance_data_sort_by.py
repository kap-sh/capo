"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UtteranceDataSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_sort_order
    import capo_lex_models_v2.types.analytics_utterance_sort_by_name


class UtteranceDataSortBy(TypedDict, closed=True):
    name: "capo_lex_models_v2.types.analytics_utterance_sort_by_name.AnalyticsUtteranceSortByName"
    """<p>The measure by which to sort the utterance analytics data.</p> <ul> <li> <p> <code>Count</code> – The number of utterances.</p> </li> <li> <p> <code>UtteranceTimestamp</code> – The date and time of the utterance.</p> </li> </ul>"""
    order: "capo_lex_models_v2.types.analytics_sort_order.AnalyticsSortOrder"
    """<p>Specifies whether to sort the results in ascending or descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UtteranceDataSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.analytics_utterance_sort_by_name

    out["name"] = (
        capo_lex_models_v2.types.analytics_utterance_sort_by_name._serialize_json(
            value["name"]
        )
    )
    import capo_lex_models_v2.types.analytics_sort_order

    out["order"] = capo_lex_models_v2.types.analytics_sort_order._serialize_json(
        value["order"]
    )
    return out
