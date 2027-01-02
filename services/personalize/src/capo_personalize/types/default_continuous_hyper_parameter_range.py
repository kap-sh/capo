"""Generated from Smithy shape ``com.amazonaws.personalize#DefaultContinuousHyperParameterRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.continuous_max_value
    import capo_personalize.types.continuous_min_value
    import capo_personalize.types.parameter_name
    import capo_personalize.types.tunable


class DefaultContinuousHyperParameterRange(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.parameter_name.ParameterName"]
    """<p>The name of the hyperparameter.</p>"""
    min_value: "capo_personalize.types.continuous_min_value.ContinuousMinValue"
    """<p>The minimum allowable value for the hyperparameter.</p>"""
    max_value: "capo_personalize.types.continuous_max_value.ContinuousMaxValue"
    """<p>The maximum allowable value for the hyperparameter.</p>"""
    is_tunable: "capo_personalize.types.tunable.Tunable"
    """<p>Whether the hyperparameter is tunable.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DefaultContinuousHyperParameterRange:
    out: DefaultContinuousHyperParameterRange = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("minValue") is not None:
        out["min_value"] = float(data["minValue"])
    else:
        out["min_value"] = 0
    if data.get("maxValue") is not None:
        out["max_value"] = float(data["maxValue"])
    else:
        out["max_value"] = 0
    if data.get("isTunable") is not None:
        out["is_tunable"] = data["isTunable"]
    else:
        out["is_tunable"] = False
    return out
