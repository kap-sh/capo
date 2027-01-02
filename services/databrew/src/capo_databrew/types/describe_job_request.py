"""Generated from Smithy shape ``com.amazonaws.databrew#DescribeJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.job_name


class DescribeJobRequest(TypedDict, closed=True):
    name: "capo_databrew.types.job_name.JobName"
    """<p>The name of the job to be described.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeJobRequest) -> dict:
    out: dict = {}
    return out
