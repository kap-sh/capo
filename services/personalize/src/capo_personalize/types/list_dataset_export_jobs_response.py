"""Generated from Smithy shape ``com.amazonaws.personalize#ListDatasetExportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.dataset_export_jobs
    import capo_personalize.types.next_token


class ListDatasetExportJobsResponse(TypedDict, closed=True):
    dataset_export_jobs: NotRequired[
        "capo_personalize.types.dataset_export_jobs.DatasetExportJobs"
    ]
    """<p>The list of dataset export jobs.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of dataset export jobs (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetExportJobsResponse:
    out: ListDatasetExportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetExportJobs") is not None:
        import capo_personalize.types.dataset_export_jobs

        out["dataset_export_jobs"] = (
            capo_personalize.types.dataset_export_jobs._deserialize_aws_json_1_1(
                data["datasetExportJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
