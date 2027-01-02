"""Generated from Smithy shape ``com.amazonaws.personalize#DefaultHyperParameterRanges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.default_categorical_hyper_parameter_ranges
    import capo_personalize.types.default_continuous_hyper_parameter_ranges
    import capo_personalize.types.default_integer_hyper_parameter_ranges


class DefaultHyperParameterRanges(TypedDict, closed=True):
    integer_hyper_parameter_ranges: NotRequired[
        "capo_personalize.types.default_integer_hyper_parameter_ranges.DefaultIntegerHyperParameterRanges"
    ]
    """<p>The integer-valued hyperparameters and their default ranges.</p>"""
    continuous_hyper_parameter_ranges: NotRequired[
        "capo_personalize.types.default_continuous_hyper_parameter_ranges.DefaultContinuousHyperParameterRanges"
    ]
    """<p>The continuous hyperparameters and their default ranges.</p>"""
    categorical_hyper_parameter_ranges: NotRequired[
        "capo_personalize.types.default_categorical_hyper_parameter_ranges.DefaultCategoricalHyperParameterRanges"
    ]
    """<p>The categorical hyperparameters and their default ranges.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DefaultHyperParameterRanges:
    out: DefaultHyperParameterRanges = {}  # type: ignore[typeddict-item]
    if data.get("integerHyperParameterRanges") is not None:
        import capo_personalize.types.default_integer_hyper_parameter_ranges

        out["integer_hyper_parameter_ranges"] = (
            capo_personalize.types.default_integer_hyper_parameter_ranges._deserialize_aws_json_1_1(
                data["integerHyperParameterRanges"]
            )
        )
    if data.get("continuousHyperParameterRanges") is not None:
        import capo_personalize.types.default_continuous_hyper_parameter_ranges

        out["continuous_hyper_parameter_ranges"] = (
            capo_personalize.types.default_continuous_hyper_parameter_ranges._deserialize_aws_json_1_1(
                data["continuousHyperParameterRanges"]
            )
        )
    if data.get("categoricalHyperParameterRanges") is not None:
        import capo_personalize.types.default_categorical_hyper_parameter_ranges

        out["categorical_hyper_parameter_ranges"] = (
            capo_personalize.types.default_categorical_hyper_parameter_ranges._deserialize_aws_json_1_1(
                data["categoricalHyperParameterRanges"]
            )
        )
    return out
