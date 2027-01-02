"""Generated from Smithy shape ``com.amazonaws.personalize#DefaultCategoricalHyperParameterRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.categorical_values
    import capo_personalize.types.parameter_name
    import capo_personalize.types.tunable


class DefaultCategoricalHyperParameterRange(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.parameter_name.ParameterName"]
    """<p>The name of the hyperparameter.</p>"""
    values: NotRequired["capo_personalize.types.categorical_values.CategoricalValues"]
    """<p>A list of the categories for the hyperparameter.</p>"""
    is_tunable: "capo_personalize.types.tunable.Tunable"
    """<p>Whether the hyperparameter is tunable.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DefaultCategoricalHyperParameterRange:
    out: DefaultCategoricalHyperParameterRange = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("values") is not None:
        import capo_personalize.types.categorical_values

        out["values"] = (
            capo_personalize.types.categorical_values._deserialize_aws_json_1_1(
                data["values"]
            )
        )
    if data.get("isTunable") is not None:
        out["is_tunable"] = data["isTunable"]
    else:
        out["is_tunable"] = False
    return out
