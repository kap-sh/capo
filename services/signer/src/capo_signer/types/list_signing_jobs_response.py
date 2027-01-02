"""Generated from Smithy shape ``com.amazonaws.signer#ListSigningJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.next_token
    import capo_signer.types.signing_jobs


class ListSigningJobsResponse(TypedDict, closed=True):
    jobs: NotRequired["capo_signer.types.signing_jobs.SigningJobs"]
    """<p>A list of your signing jobs.</p>"""
    next_token: NotRequired["capo_signer.types.next_token.NextToken"]
    """<p>String for specifying the next set of paginated results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSigningJobsResponse:
    out: ListSigningJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_signer.types.signing_jobs

        out["jobs"] = capo_signer.types.signing_jobs._deserialize_json(data["jobs"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
