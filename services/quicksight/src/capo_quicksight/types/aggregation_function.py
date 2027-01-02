"""Generated from Smithy shape ``com.amazonaws.quicksight#AggregationFunction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.attribute_aggregation_function
    import capo_quicksight.types.categorical_aggregation_function
    import capo_quicksight.types.date_aggregation_function
    import capo_quicksight.types.numerical_aggregation_function


class AggregationFunction(TypedDict, closed=True):
    numerical_aggregation_function: NotRequired[
        "capo_quicksight.types.numerical_aggregation_function.NumericalAggregationFunction"
    ]
    """<p>Aggregation for numerical values.</p>"""
    categorical_aggregation_function: NotRequired[
        "capo_quicksight.types.categorical_aggregation_function.CategoricalAggregationFunction"
    ]
    """<p>Aggregation for categorical values.</p> <ul> <li> <p> <code>COUNT</code>: Aggregate by the total number of values, including duplicates.</p> </li> <li> <p> <code>DISTINCT_COUNT</code>: Aggregate by the total number of distinct values.</p> </li> </ul>"""
    date_aggregation_function: NotRequired[
        "capo_quicksight.types.date_aggregation_function.DateAggregationFunction"
    ]
    """<p>Aggregation for date values.</p> <ul> <li> <p> <code>COUNT</code>: Aggregate by the total number of values, including duplicates.</p> </li> <li> <p> <code>DISTINCT_COUNT</code>: Aggregate by the total number of distinct values.</p> </li> <li> <p> <code>MIN</code>: Select the smallest date value.</p> </li> <li> <p> <code>MAX</code>: Select the largest date value.</p> </li> </ul>"""
    attribute_aggregation_function: NotRequired[
        "capo_quicksight.types.attribute_aggregation_function.AttributeAggregationFunction"
    ]
    """<p>Aggregation for attributes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AggregationFunction) -> dict:
    out: dict = {}
    if "numerical_aggregation_function" in value:
        import capo_quicksight.types.numerical_aggregation_function

        out["NumericalAggregationFunction"] = (
            capo_quicksight.types.numerical_aggregation_function._serialize_json(
                value["numerical_aggregation_function"]
            )
        )
    if "categorical_aggregation_function" in value:
        import capo_quicksight.types.categorical_aggregation_function

        out["CategoricalAggregationFunction"] = (
            capo_quicksight.types.categorical_aggregation_function._serialize_json(
                value["categorical_aggregation_function"]
            )
        )
    if "date_aggregation_function" in value:
        import capo_quicksight.types.date_aggregation_function

        out["DateAggregationFunction"] = (
            capo_quicksight.types.date_aggregation_function._serialize_json(
                value["date_aggregation_function"]
            )
        )
    if "attribute_aggregation_function" in value:
        import capo_quicksight.types.attribute_aggregation_function

        out["AttributeAggregationFunction"] = (
            capo_quicksight.types.attribute_aggregation_function._serialize_json(
                value["attribute_aggregation_function"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AggregationFunction:
    out: AggregationFunction = {}  # type: ignore[typeddict-item]
    if data.get("NumericalAggregationFunction") is not None:
        import capo_quicksight.types.numerical_aggregation_function

        out["numerical_aggregation_function"] = (
            capo_quicksight.types.numerical_aggregation_function._deserialize_json(
                data["NumericalAggregationFunction"]
            )
        )
    if data.get("CategoricalAggregationFunction") is not None:
        import capo_quicksight.types.categorical_aggregation_function

        out["categorical_aggregation_function"] = (
            capo_quicksight.types.categorical_aggregation_function._deserialize_json(
                data["CategoricalAggregationFunction"]
            )
        )
    if data.get("DateAggregationFunction") is not None:
        import capo_quicksight.types.date_aggregation_function

        out["date_aggregation_function"] = (
            capo_quicksight.types.date_aggregation_function._deserialize_json(
                data["DateAggregationFunction"]
            )
        )
    if data.get("AttributeAggregationFunction") is not None:
        import capo_quicksight.types.attribute_aggregation_function

        out["attribute_aggregation_function"] = (
            capo_quicksight.types.attribute_aggregation_function._deserialize_json(
                data["AttributeAggregationFunction"]
            )
        )
    return out
