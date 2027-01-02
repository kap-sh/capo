"""Generated from Smithy shape ``com.amazonaws.batch#DescribeJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.job_detail_list


class DescribeJobsResponse(TypedDict, closed=True):
    jobs: NotRequired["capo_batch.types.job_detail_list.JobDetailList"]
    """<p>The list of jobs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeJobsResponse:
    out: DescribeJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_batch.types.job_detail_list

        out["jobs"] = capo_batch.types.job_detail_list._deserialize_json(data["jobs"])
    return out
