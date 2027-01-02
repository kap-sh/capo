"""Generated from Smithy shape ``com.amazonaws.forecast#ListPredictorBacktestExportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.next_token
    import capo_forecast.types.predictor_backtest_export_jobs


class ListPredictorBacktestExportJobsResponse(TypedDict, closed=True):
    predictor_backtest_export_jobs: NotRequired[
        "capo_forecast.types.predictor_backtest_export_jobs.PredictorBacktestExportJobs"
    ]
    """<p>An array of objects that summarize the properties of each predictor backtest export job.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>Returns this token if the response is truncated. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPredictorBacktestExportJobsResponse:
    out: ListPredictorBacktestExportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PredictorBacktestExportJobs") is not None:
        import capo_forecast.types.predictor_backtest_export_jobs

        out["predictor_backtest_export_jobs"] = (
            capo_forecast.types.predictor_backtest_export_jobs._deserialize_aws_json_1_1(
                data["PredictorBacktestExportJobs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
