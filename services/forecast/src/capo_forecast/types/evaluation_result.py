"""Generated from Smithy shape ``com.amazonaws.forecast#EvaluationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.test_windows


class EvaluationResult(TypedDict, closed=True):
    algorithm_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the algorithm that was evaluated.</p>"""
    test_windows: NotRequired["capo_forecast.types.test_windows.TestWindows"]
    """<p>The array of test windows used for evaluating the algorithm. The <code>NumberOfBacktestWindows</code> from the <a>EvaluationParameters</a> object determines the number of windows in the array.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EvaluationResult:
    out: EvaluationResult = {}  # type: ignore[typeddict-item]
    if data.get("AlgorithmArn") is not None:
        out["algorithm_arn"] = data["AlgorithmArn"]
    if data.get("TestWindows") is not None:
        import capo_forecast.types.test_windows

        out["test_windows"] = (
            capo_forecast.types.test_windows._deserialize_aws_json_1_1(
                data["TestWindows"]
            )
        )
    return out
