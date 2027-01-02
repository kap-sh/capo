"""Generated from Smithy shape ``com.amazonaws.personalize#CategoricalHyperParameterRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.categorical_values
    import capo_personalize.types.parameter_name


class CategoricalHyperParameterRange(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.parameter_name.ParameterName"]
    """<p>The name of the hyperparameter.</p>"""
    values: NotRequired["capo_personalize.types.categorical_values.CategoricalValues"]
    """<p>A list of the categories for the hyperparameter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CategoricalHyperParameterRange) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "values" in value:
        import capo_personalize.types.categorical_values

        out["values"] = (
            capo_personalize.types.categorical_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CategoricalHyperParameterRange:
    out: CategoricalHyperParameterRange = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("values") is not None:
        import capo_personalize.types.categorical_values

        out["values"] = (
            capo_personalize.types.categorical_values._deserialize_aws_json_1_1(
                data["values"]
            )
        )
    return out
