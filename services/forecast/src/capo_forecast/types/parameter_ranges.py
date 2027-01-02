"""Generated from Smithy shape ``com.amazonaws.forecast#ParameterRanges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.categorical_parameter_ranges
    import capo_forecast.types.continuous_parameter_ranges
    import capo_forecast.types.integer_parameter_ranges


class ParameterRanges(TypedDict, closed=True):
    categorical_parameter_ranges: NotRequired[
        "capo_forecast.types.categorical_parameter_ranges.CategoricalParameterRanges"
    ]
    """<p>Specifies the tunable range for each categorical hyperparameter.</p>"""
    continuous_parameter_ranges: NotRequired[
        "capo_forecast.types.continuous_parameter_ranges.ContinuousParameterRanges"
    ]
    """<p>Specifies the tunable range for each continuous hyperparameter.</p>"""
    integer_parameter_ranges: NotRequired[
        "capo_forecast.types.integer_parameter_ranges.IntegerParameterRanges"
    ]
    """<p>Specifies the tunable range for each integer hyperparameter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterRanges) -> dict:
    out: dict = {}
    if "categorical_parameter_ranges" in value:
        import capo_forecast.types.categorical_parameter_ranges

        out["CategoricalParameterRanges"] = (
            capo_forecast.types.categorical_parameter_ranges._serialize_aws_json_1_1(
                value["categorical_parameter_ranges"]
            )
        )
    if "continuous_parameter_ranges" in value:
        import capo_forecast.types.continuous_parameter_ranges

        out["ContinuousParameterRanges"] = (
            capo_forecast.types.continuous_parameter_ranges._serialize_aws_json_1_1(
                value["continuous_parameter_ranges"]
            )
        )
    if "integer_parameter_ranges" in value:
        import capo_forecast.types.integer_parameter_ranges

        out["IntegerParameterRanges"] = (
            capo_forecast.types.integer_parameter_ranges._serialize_aws_json_1_1(
                value["integer_parameter_ranges"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ParameterRanges:
    out: ParameterRanges = {}  # type: ignore[typeddict-item]
    if data.get("CategoricalParameterRanges") is not None:
        import capo_forecast.types.categorical_parameter_ranges

        out["categorical_parameter_ranges"] = (
            capo_forecast.types.categorical_parameter_ranges._deserialize_aws_json_1_1(
                data["CategoricalParameterRanges"]
            )
        )
    if data.get("ContinuousParameterRanges") is not None:
        import capo_forecast.types.continuous_parameter_ranges

        out["continuous_parameter_ranges"] = (
            capo_forecast.types.continuous_parameter_ranges._deserialize_aws_json_1_1(
                data["ContinuousParameterRanges"]
            )
        )
    if data.get("IntegerParameterRanges") is not None:
        import capo_forecast.types.integer_parameter_ranges

        out["integer_parameter_ranges"] = (
            capo_forecast.types.integer_parameter_ranges._deserialize_aws_json_1_1(
                data["IntegerParameterRanges"]
            )
        )
    return out
