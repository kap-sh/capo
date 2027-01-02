"""Generated from Smithy shape ``com.amazonaws.forecast#ListDatasetImportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.dataset_import_jobs
    import capo_forecast.types.next_token


class ListDatasetImportJobsResponse(TypedDict, closed=True):
    dataset_import_jobs: NotRequired[
        "capo_forecast.types.dataset_import_jobs.DatasetImportJobs"
    ]
    """<p>An array of objects that summarize each dataset import job's properties.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetImportJobsResponse:
    out: ListDatasetImportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetImportJobs") is not None:
        import capo_forecast.types.dataset_import_jobs

        out["dataset_import_jobs"] = (
            capo_forecast.types.dataset_import_jobs._deserialize_aws_json_1_1(
                data["DatasetImportJobs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
