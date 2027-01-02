"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.test_window_details


class PredictorExecution(TypedDict, closed=True):
    algorithm_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The ARN of the algorithm used to test the predictor.</p>"""
    test_windows: NotRequired[
        "capo_forecast.types.test_window_details.TestWindowDetails"
    ]
    """<p>An array of test windows used to evaluate the algorithm. The <code>NumberOfBacktestWindows</code> from the object determines the number of windows in the array.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PredictorExecution:
    out: PredictorExecution = {}  # type: ignore[typeddict-item]
    if data.get("AlgorithmArn") is not None:
        out["algorithm_arn"] = data["AlgorithmArn"]
    if data.get("TestWindows") is not None:
        import capo_forecast.types.test_window_details

        out["test_windows"] = (
            capo_forecast.types.test_window_details._deserialize_aws_json_1_1(
                data["TestWindows"]
            )
        )
    return out
