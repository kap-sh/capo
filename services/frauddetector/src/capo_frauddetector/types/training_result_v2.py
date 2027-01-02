"""Generated from Smithy shape ``com.amazonaws.frauddetector#TrainingResultV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.aggregated_variables_importance_metrics
    import capo_frauddetector.types.data_validation_metrics
    import capo_frauddetector.types.training_metrics_v2
    import capo_frauddetector.types.variable_importance_metrics


class TrainingResultV2(TypedDict, closed=True):
    data_validation_metrics: NotRequired[
        "capo_frauddetector.types.data_validation_metrics.DataValidationMetrics"
    ]
    training_metrics_v2: NotRequired[
        "capo_frauddetector.types.training_metrics_v2.TrainingMetricsV2"
    ]
    """<p> The training metric details. </p>"""
    variable_importance_metrics: NotRequired[
        "capo_frauddetector.types.variable_importance_metrics.VariableImportanceMetrics"
    ]
    aggregated_variables_importance_metrics: NotRequired[
        "capo_frauddetector.types.aggregated_variables_importance_metrics.AggregatedVariablesImportanceMetrics"
    ]
    """<p> The variable importance metrics of the aggregated variables. </p> <p>Account Takeover Insights (ATI) model uses event variables from the login data you provide to continuously calculate a set of variables (aggregated variables) based on historical events. For example, your ATI model might calculate the number of times an user has logged in using the same IP address. In this case, event variables used to derive the aggregated variables are <code>IP address</code> and <code>user</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingResultV2:
    out: TrainingResultV2 = {}  # type: ignore[typeddict-item]
    if data.get("dataValidationMetrics") is not None:
        import capo_frauddetector.types.data_validation_metrics

        out["data_validation_metrics"] = (
            capo_frauddetector.types.data_validation_metrics._deserialize_aws_json_1_1(
                data["dataValidationMetrics"]
            )
        )
    if data.get("trainingMetricsV2") is not None:
        import capo_frauddetector.types.training_metrics_v2

        out["training_metrics_v2"] = (
            capo_frauddetector.types.training_metrics_v2._deserialize_aws_json_1_1(
                data["trainingMetricsV2"]
            )
        )
    if data.get("variableImportanceMetrics") is not None:
        import capo_frauddetector.types.variable_importance_metrics

        out["variable_importance_metrics"] = (
            capo_frauddetector.types.variable_importance_metrics._deserialize_aws_json_1_1(
                data["variableImportanceMetrics"]
            )
        )
    if data.get("aggregatedVariablesImportanceMetrics") is not None:
        import capo_frauddetector.types.aggregated_variables_importance_metrics

        out["aggregated_variables_importance_metrics"] = (
            capo_frauddetector.types.aggregated_variables_importance_metrics._deserialize_aws_json_1_1(
                data["aggregatedVariablesImportanceMetrics"]
            )
        )
    return out
