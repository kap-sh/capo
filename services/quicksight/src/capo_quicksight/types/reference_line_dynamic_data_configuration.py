"""Generated from Smithy shape ``com.amazonaws.quicksight#ReferenceLineDynamicDataConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.aggregation_function
    import capo_quicksight.types.column_identifier
    import capo_quicksight.types.numerical_aggregation_function


class ReferenceLineDynamicDataConfiguration(TypedDict, closed=True):
    column: "capo_quicksight.types.column_identifier.ColumnIdentifier"
    """<p>The column that the dynamic data targets.</p>"""
    measure_aggregation_function: NotRequired[
        "capo_quicksight.types.aggregation_function.AggregationFunction"
    ]
    """<p>The aggregation function that is used in the dynamic data.</p>"""
    calculation: "capo_quicksight.types.numerical_aggregation_function.NumericalAggregationFunction"
    """<p>The calculation that is used in the dynamic data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReferenceLineDynamicDataConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.column_identifier

    out["Column"] = capo_quicksight.types.column_identifier._serialize_json(
        value["column"]
    )
    if "measure_aggregation_function" in value:
        import capo_quicksight.types.aggregation_function

        out["MeasureAggregationFunction"] = (
            capo_quicksight.types.aggregation_function._serialize_json(
                value["measure_aggregation_function"]
            )
        )
    import capo_quicksight.types.numerical_aggregation_function

    out["Calculation"] = (
        capo_quicksight.types.numerical_aggregation_function._serialize_json(
            value["calculation"]
        )
    )
    return out


def _deserialize_json(data: dict) -> ReferenceLineDynamicDataConfiguration:
    out: ReferenceLineDynamicDataConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Column") is not None:
        import capo_quicksight.types.column_identifier

        out["column"] = capo_quicksight.types.column_identifier._deserialize_json(
            data["Column"]
        )
    else:
        raise DeserializationError(
            "ReferenceLineDynamicDataConfiguration.column required"
        )
    if data.get("MeasureAggregationFunction") is not None:
        import capo_quicksight.types.aggregation_function

        out["measure_aggregation_function"] = (
            capo_quicksight.types.aggregation_function._deserialize_json(
                data["MeasureAggregationFunction"]
            )
        )
    if data.get("Calculation") is not None:
        import capo_quicksight.types.numerical_aggregation_function

        out["calculation"] = (
            capo_quicksight.types.numerical_aggregation_function._deserialize_json(
                data["Calculation"]
            )
        )
    else:
        raise DeserializationError(
            "ReferenceLineDynamicDataConfiguration.calculation required"
        )
    return out
