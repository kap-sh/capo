"""Generated from Smithy shape ``com.amazonaws.personalize#ListDatasetImportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.dataset_import_jobs
    import capo_personalize.types.next_token


class ListDatasetImportJobsResponse(TypedDict, closed=True):
    dataset_import_jobs: NotRequired[
        "capo_personalize.types.dataset_import_jobs.DatasetImportJobs"
    ]
    """<p>The list of dataset import jobs.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of dataset import jobs (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetImportJobsResponse:
    out: ListDatasetImportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetImportJobs") is not None:
        import capo_personalize.types.dataset_import_jobs

        out["dataset_import_jobs"] = (
            capo_personalize.types.dataset_import_jobs._deserialize_aws_json_1_1(
                data["datasetImportJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
