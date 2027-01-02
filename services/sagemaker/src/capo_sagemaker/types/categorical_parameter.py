"""Generated from Smithy shape ``com.amazonaws.sagemaker#CategoricalParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.categorical_parameter_range_values
    import capo_sagemaker.types.string64


class CategoricalParameter(TypedDict, closed=True):
    name: NotRequired["capo_sagemaker.types.string64.String64"]
    """<p>The Name of the environment variable.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.categorical_parameter_range_values.CategoricalParameterRangeValues"
    ]
    """<p>The list of values you can pass.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CategoricalParameter) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "value" in value:
        import capo_sagemaker.types.categorical_parameter_range_values

        out["Value"] = (
            capo_sagemaker.types.categorical_parameter_range_values._serialize_aws_json_1_1(
                value["value"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CategoricalParameter:
    out: CategoricalParameter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Value") is not None:
        import capo_sagemaker.types.categorical_parameter_range_values

        out["value"] = (
            capo_sagemaker.types.categorical_parameter_range_values._deserialize_aws_json_1_1(
                data["Value"]
            )
        )
    return out
