"""Generated from Smithy shape ``com.amazonaws.omics#ListReadSetActivationJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.activate_read_set_job_list
    import capo_omics.types.next_token


class ListReadSetActivationJobsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_omics.types.next_token.NextToken"]
    """<p>A pagination token that's included if more results are available.</p>"""
    activation_jobs: NotRequired[
        "capo_omics.types.activate_read_set_job_list.ActivateReadSetJobList"
    ]
    """<p>A list of jobs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReadSetActivationJobsResponse:
    out: ListReadSetActivationJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("activationJobs") is not None:
        import capo_omics.types.activate_read_set_job_list

        out["activation_jobs"] = (
            capo_omics.types.activate_read_set_job_list._deserialize_json(
                data["activationJobs"]
            )
        )
    return out
