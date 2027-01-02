"""Generated from Smithy shape ``com.amazonaws.sagemaker#EnvironmentParameterRanges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.categorical_parameters


class EnvironmentParameterRanges(TypedDict, closed=True):
    categorical_parameter_ranges: NotRequired[
        "capo_sagemaker.types.categorical_parameters.CategoricalParameters"
    ]
    """<p>Specified a list of parameters for each category.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EnvironmentParameterRanges) -> dict:
    out: dict = {}
    if "categorical_parameter_ranges" in value:
        import capo_sagemaker.types.categorical_parameters

        out["CategoricalParameterRanges"] = (
            capo_sagemaker.types.categorical_parameters._serialize_aws_json_1_1(
                value["categorical_parameter_ranges"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> EnvironmentParameterRanges:
    out: EnvironmentParameterRanges = {}  # type: ignore[typeddict-item]
    if data.get("CategoricalParameterRanges") is not None:
        import capo_sagemaker.types.categorical_parameters

        out["categorical_parameter_ranges"] = (
            capo_sagemaker.types.categorical_parameters._deserialize_aws_json_1_1(
                data["CategoricalParameterRanges"]
            )
        )
    return out
