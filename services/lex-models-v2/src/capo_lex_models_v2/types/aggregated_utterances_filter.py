"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AggregatedUtterancesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.aggregated_utterances_filter_name
    import capo_lex_models_v2.types.aggregated_utterances_filter_operator
    import capo_lex_models_v2.types.filter_values


class AggregatedUtterancesFilter(TypedDict, closed=True):
    name: "capo_lex_models_v2.types.aggregated_utterances_filter_name.AggregatedUtterancesFilterName"
    """<p>The name of the field to filter the utterance list.</p>"""
    values: "capo_lex_models_v2.types.filter_values.FilterValues"
    """<p>The value to use for filtering the list of bots.</p>"""
    operator: "capo_lex_models_v2.types.aggregated_utterances_filter_operator.AggregatedUtterancesFilterOperator"
    """<p>The operator to use for the filter. Specify <code>EQ</code> when the <code>ListAggregatedUtterances</code> operation should return only utterances that equal the specified value. Specify <code>CO</code> when the <code>ListAggregatedUtterances</code> operation should return utterances that contain the specified value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AggregatedUtterancesFilter) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.aggregated_utterances_filter_name

    out["name"] = (
        capo_lex_models_v2.types.aggregated_utterances_filter_name._serialize_json(
            value["name"]
        )
    )
    import capo_lex_models_v2.types.filter_values

    out["values"] = capo_lex_models_v2.types.filter_values._serialize_json(
        value["values"]
    )
    import capo_lex_models_v2.types.aggregated_utterances_filter_operator

    out["operator"] = (
        capo_lex_models_v2.types.aggregated_utterances_filter_operator._serialize_json(
            value["operator"]
        )
    )
    return out
