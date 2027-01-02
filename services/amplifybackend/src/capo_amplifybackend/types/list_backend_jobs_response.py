"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListBackendJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.list_of_backend_job_resp_obj


class ListBackendJobsResponse(TypedDict, closed=True):
    jobs: NotRequired[
        "capo_amplifybackend.types.list_of_backend_job_resp_obj.ListOfBackendJobRespObj"
    ]
    """<p>An array of jobs and their properties.</p>"""
    next_token: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBackendJobsResponse:
    out: ListBackendJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_amplifybackend.types.list_of_backend_job_resp_obj

        out["jobs"] = (
            capo_amplifybackend.types.list_of_backend_job_resp_obj._deserialize_json(
                data["jobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
