"""Generated from Smithy shape ``com.amazonaws.forecast#ListForecastExportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.forecast_export_jobs
    import capo_forecast.types.next_token


class ListForecastExportJobsResponse(TypedDict, closed=True):
    forecast_export_jobs: NotRequired[
        "capo_forecast.types.forecast_export_jobs.ForecastExportJobs"
    ]
    """<p>An array of objects that summarize each export job's properties.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListForecastExportJobsResponse:
    out: ListForecastExportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ForecastExportJobs") is not None:
        import capo_forecast.types.forecast_export_jobs

        out["forecast_export_jobs"] = (
            capo_forecast.types.forecast_export_jobs._deserialize_aws_json_1_1(
                data["ForecastExportJobs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
