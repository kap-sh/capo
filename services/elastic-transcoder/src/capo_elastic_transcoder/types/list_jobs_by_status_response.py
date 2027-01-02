"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#ListJobsByStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.id
    import capo_elastic_transcoder.types.jobs


class ListJobsByStatusResponse(TypedDict, closed=True):
    jobs: NotRequired["capo_elastic_transcoder.types.jobs.Jobs"]
    """<p>An array of <code>Job</code> objects that have the specified status.</p>"""
    next_page_token: NotRequired["capo_elastic_transcoder.types.id.Id"]
    """<p> A value that you use to access the second and subsequent pages of results, if any. When the jobs in the specified pipeline fit on one page or when you've reached the last page of results, the value of <code>NextPageToken</code> is <code>null</code>. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobsByStatusResponse:
    out: ListJobsByStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("Jobs") is not None:
        import capo_elastic_transcoder.types.jobs

        out["jobs"] = capo_elastic_transcoder.types.jobs._deserialize_json(data["Jobs"])
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
