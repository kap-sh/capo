"""Generated from Smithy shape ``com.amazonaws.quicksight#ValueColumnConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_prep_aggregation_function


class ValueColumnConfiguration(TypedDict, closed=True):
    aggregation_function: NotRequired[
        "capo_quicksight.types.data_prep_aggregation_function.DataPrepAggregationFunction"
    ]
    """<p>The aggregation function to apply when multiple values map to the same pivoted cell.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ValueColumnConfiguration) -> dict:
    out: dict = {}
    if "aggregation_function" in value:
        import capo_quicksight.types.data_prep_aggregation_function

        out["AggregationFunction"] = (
            capo_quicksight.types.data_prep_aggregation_function._serialize_json(
                value["aggregation_function"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ValueColumnConfiguration:
    out: ValueColumnConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AggregationFunction") is not None:
        import capo_quicksight.types.data_prep_aggregation_function

        out["aggregation_function"] = (
            capo_quicksight.types.data_prep_aggregation_function._deserialize_json(
                data["AggregationFunction"]
            )
        )
    return out
