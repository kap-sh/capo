"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorExecutionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.predictor_executions


class PredictorExecutionDetails(TypedDict, closed=True):
    predictor_executions: NotRequired[
        "capo_forecast.types.predictor_executions.PredictorExecutions"
    ]
    """<p>An array of the backtests performed to evaluate the accuracy of the predictor against a particular algorithm. The <code>NumberOfBacktestWindows</code> from the object determines the number of windows in the array.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PredictorExecutionDetails:
    out: PredictorExecutionDetails = {}  # type: ignore[typeddict-item]
    if data.get("PredictorExecutions") is not None:
        import capo_forecast.types.predictor_executions

        out["predictor_executions"] = (
            capo_forecast.types.predictor_executions._deserialize_aws_json_1_1(
                data["PredictorExecutions"]
            )
        )
    return out
