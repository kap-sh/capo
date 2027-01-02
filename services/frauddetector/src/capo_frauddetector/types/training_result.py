"""Generated from Smithy shape ``com.amazonaws.frauddetector#TrainingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.data_validation_metrics
    import capo_frauddetector.types.training_metrics
    import capo_frauddetector.types.variable_importance_metrics


class TrainingResult(TypedDict, closed=True):
    data_validation_metrics: NotRequired[
        "capo_frauddetector.types.data_validation_metrics.DataValidationMetrics"
    ]
    """<p>The validation metrics.</p>"""
    training_metrics: NotRequired[
        "capo_frauddetector.types.training_metrics.TrainingMetrics"
    ]
    """<p>The training metric details.</p>"""
    variable_importance_metrics: NotRequired[
        "capo_frauddetector.types.variable_importance_metrics.VariableImportanceMetrics"
    ]
    """<p>The variable importance metrics.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingResult:
    out: TrainingResult = {}  # type: ignore[typeddict-item]
    if data.get("dataValidationMetrics") is not None:
        import capo_frauddetector.types.data_validation_metrics

        out["data_validation_metrics"] = (
            capo_frauddetector.types.data_validation_metrics._deserialize_aws_json_1_1(
                data["dataValidationMetrics"]
            )
        )
    if data.get("trainingMetrics") is not None:
        import capo_frauddetector.types.training_metrics

        out["training_metrics"] = (
            capo_frauddetector.types.training_metrics._deserialize_aws_json_1_1(
                data["trainingMetrics"]
            )
        )
    if data.get("variableImportanceMetrics") is not None:
        import capo_frauddetector.types.variable_importance_metrics

        out["variable_importance_metrics"] = (
            capo_frauddetector.types.variable_importance_metrics._deserialize_aws_json_1_1(
                data["variableImportanceMetrics"]
            )
        )
    return out
