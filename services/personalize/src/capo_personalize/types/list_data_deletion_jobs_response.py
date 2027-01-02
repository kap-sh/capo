"""Generated from Smithy shape ``com.amazonaws.personalize#ListDataDeletionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.data_deletion_jobs
    import capo_personalize.types.next_token


class ListDataDeletionJobsResponse(TypedDict, closed=True):
    data_deletion_jobs: NotRequired[
        "capo_personalize.types.data_deletion_jobs.DataDeletionJobs"
    ]
    """<p>The list of data deletion jobs.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of data deletion jobs (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDataDeletionJobsResponse:
    out: ListDataDeletionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataDeletionJobs") is not None:
        import capo_personalize.types.data_deletion_jobs

        out["data_deletion_jobs"] = (
            capo_personalize.types.data_deletion_jobs._deserialize_aws_json_1_1(
                data["dataDeletionJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
