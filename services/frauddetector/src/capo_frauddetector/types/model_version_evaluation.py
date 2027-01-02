"""Generated from Smithy shape ``com.amazonaws.frauddetector#ModelVersionEvaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.prediction_explanations
    import capo_frauddetector.types.string


class ModelVersionEvaluation(TypedDict, closed=True):
    output_variable_name: NotRequired["capo_frauddetector.types.string.string"]
    """<p> The output variable name. </p>"""
    evaluation_score: NotRequired["capo_frauddetector.types.string.string"]
    """<p> The evaluation score generated for the model version. </p>"""
    prediction_explanations: NotRequired[
        "capo_frauddetector.types.prediction_explanations.PredictionExplanations"
    ]
    """<p> The prediction explanations generated for the model version. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelVersionEvaluation:
    out: ModelVersionEvaluation = {}  # type: ignore[typeddict-item]
    if data.get("outputVariableName") is not None:
        out["output_variable_name"] = data["outputVariableName"]
    if data.get("evaluationScore") is not None:
        out["evaluation_score"] = data["evaluationScore"]
    if data.get("predictionExplanations") is not None:
        import capo_frauddetector.types.prediction_explanations

        out["prediction_explanations"] = (
            capo_frauddetector.types.prediction_explanations._deserialize_aws_json_1_1(
                data["predictionExplanations"]
            )
        )
    return out
