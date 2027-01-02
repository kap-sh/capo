"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UtteranceAggregationDuration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.relative_aggregation_duration


class UtteranceAggregationDuration(TypedDict, closed=True):
    relative_aggregation_duration: "capo_lex_models_v2.types.relative_aggregation_duration.RelativeAggregationDuration"
    """<p>The desired time window for aggregating utterances. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UtteranceAggregationDuration) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.relative_aggregation_duration

    out["relativeAggregationDuration"] = (
        capo_lex_models_v2.types.relative_aggregation_duration._serialize_json(
            value["relative_aggregation_duration"]
        )
    )
    return out


def _deserialize_json(data: dict) -> UtteranceAggregationDuration:
    out: UtteranceAggregationDuration = {}  # type: ignore[typeddict-item]
    if data.get("relativeAggregationDuration") is not None:
        import capo_lex_models_v2.types.relative_aggregation_duration

        out["relative_aggregation_duration"] = (
            capo_lex_models_v2.types.relative_aggregation_duration._deserialize_json(
                data["relativeAggregationDuration"]
            )
        )
    else:
        raise DeserializationError(
            "UtteranceAggregationDuration.relative_aggregation_duration required"
        )
    return out
