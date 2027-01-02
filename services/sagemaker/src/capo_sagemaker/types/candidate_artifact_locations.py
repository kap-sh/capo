"""Generated from Smithy shape ``com.amazonaws.sagemaker#CandidateArtifactLocations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.backtest_results_location
    import capo_sagemaker.types.explainability_location
    import capo_sagemaker.types.model_insights_location


class CandidateArtifactLocations(TypedDict, closed=True):
    explainability: NotRequired[
        "capo_sagemaker.types.explainability_location.ExplainabilityLocation"
    ]
    """<p>The Amazon S3 prefix to the explainability artifacts generated for the AutoML candidate.</p>"""
    model_insights: NotRequired[
        "capo_sagemaker.types.model_insights_location.ModelInsightsLocation"
    ]
    """<p>The Amazon S3 prefix to the model insight artifacts generated for the AutoML candidate.</p>"""
    backtest_results: NotRequired[
        "capo_sagemaker.types.backtest_results_location.BacktestResultsLocation"
    ]
    """<p>The Amazon S3 prefix to the accuracy metrics and the inference results observed over the testing window. Available only for the time-series forecasting problem type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CandidateArtifactLocations:
    out: CandidateArtifactLocations = {}  # type: ignore[typeddict-item]
    if data.get("Explainability") is not None:
        out["explainability"] = data["Explainability"]
    if data.get("ModelInsights") is not None:
        out["model_insights"] = data["ModelInsights"]
    if data.get("BacktestResults") is not None:
        out["backtest_results"] = data["BacktestResults"]
    return out
