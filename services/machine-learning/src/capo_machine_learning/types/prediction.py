"""Generated from Smithy shape ``com.amazonaws.machinelearning#Prediction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.details_map
    import capo_machine_learning.types.float_label
    import capo_machine_learning.types.label
    import capo_machine_learning.types.score_value_per_label_map


class Prediction(TypedDict, closed=True):
    predicted_label: NotRequired["capo_machine_learning.types.label.Label"]
    """<p>The prediction label for either a <code>BINARY</code> or <code>MULTICLASS</code> <code>MLModel</code>.</p>"""
    predicted_value: NotRequired["capo_machine_learning.types.float_label.floatLabel"]
    """<p>The prediction value for <code>REGRESSION</code> <code>MLModel</code>.</p>"""
    predicted_scores: NotRequired[
        "capo_machine_learning.types.score_value_per_label_map.ScoreValuePerLabelMap"
    ]
    details: NotRequired["capo_machine_learning.types.details_map.DetailsMap"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Prediction:
    out: Prediction = {}  # type: ignore[typeddict-item]
    if data.get("predictedLabel") is not None:
        out["predicted_label"] = data["predictedLabel"]
    if data.get("predictedValue") is not None:
        out["predicted_value"] = float(data["predictedValue"])
    if data.get("predictedScores") is not None:
        import capo_machine_learning.types.score_value_per_label_map

        out["predicted_scores"] = (
            capo_machine_learning.types.score_value_per_label_map._deserialize_aws_json_1_1(
                data["predictedScores"]
            )
        )
    if data.get("details") is not None:
        import capo_machine_learning.types.details_map

        out["details"] = (
            capo_machine_learning.types.details_map._deserialize_aws_json_1_1(
                data["details"]
            )
        )
    return out
