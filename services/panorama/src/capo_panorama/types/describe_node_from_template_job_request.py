"""Generated from Smithy shape ``com.amazonaws.panorama#DescribeNodeFromTemplateJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.job_id


class DescribeNodeFromTemplateJobRequest(TypedDict, closed=True):
    job_id: "capo_panorama.types.job_id.JobId"
    """<p>The job's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeNodeFromTemplateJobRequest) -> dict:
    out: dict = {}
    return out
