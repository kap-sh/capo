"""Generated from Smithy shape ``com.amazonaws.sagemaker#TuningJobCompletionCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.best_objective_not_improving
    import capo_sagemaker.types.convergence_detected
    import capo_sagemaker.types.target_objective_metric_value


class TuningJobCompletionCriteria(TypedDict, closed=True):
    target_objective_metric_value: NotRequired[
        "capo_sagemaker.types.target_objective_metric_value.TargetObjectiveMetricValue"
    ]
    """<p>The value of the objective metric.</p>"""
    best_objective_not_improving: NotRequired[
        "capo_sagemaker.types.best_objective_not_improving.BestObjectiveNotImproving"
    ]
    """<p>A flag to stop your hyperparameter tuning job if model performance fails to improve as evaluated against an objective function.</p>"""
    convergence_detected: NotRequired[
        "capo_sagemaker.types.convergence_detected.ConvergenceDetected"
    ]
    """<p>A flag to top your hyperparameter tuning job if automatic model tuning (AMT) has detected that your model has converged as evaluated against your objective function.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TuningJobCompletionCriteria) -> dict:
    out: dict = {}
    if "target_objective_metric_value" in value:
        out["TargetObjectiveMetricValue"] = (
            "NaN"
            if value["target_objective_metric_value"]
            != value["target_objective_metric_value"]
            else "Infinity"
            if value["target_objective_metric_value"] == float("inf")
            else "-Infinity"
            if value["target_objective_metric_value"] == float("-inf")
            else value["target_objective_metric_value"]
        )
    if "best_objective_not_improving" in value:
        import capo_sagemaker.types.best_objective_not_improving

        out["BestObjectiveNotImproving"] = (
            capo_sagemaker.types.best_objective_not_improving._serialize_aws_json_1_1(
                value["best_objective_not_improving"]
            )
        )
    if "convergence_detected" in value:
        import capo_sagemaker.types.convergence_detected

        out["ConvergenceDetected"] = (
            capo_sagemaker.types.convergence_detected._serialize_aws_json_1_1(
                value["convergence_detected"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TuningJobCompletionCriteria:
    out: TuningJobCompletionCriteria = {}  # type: ignore[typeddict-item]
    if data.get("TargetObjectiveMetricValue") is not None:
        out["target_objective_metric_value"] = float(data["TargetObjectiveMetricValue"])
    if data.get("BestObjectiveNotImproving") is not None:
        import capo_sagemaker.types.best_objective_not_improving

        out["best_objective_not_improving"] = (
            capo_sagemaker.types.best_objective_not_improving._deserialize_aws_json_1_1(
                data["BestObjectiveNotImproving"]
            )
        )
    if data.get("ConvergenceDetected") is not None:
        import capo_sagemaker.types.convergence_detected

        out["convergence_detected"] = (
            capo_sagemaker.types.convergence_detected._deserialize_aws_json_1_1(
                data["ConvergenceDetected"]
            )
        )
    return out
