"""Generated from Smithy shape ``com.amazonaws.iot#DescribeJobTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_template_id


class DescribeJobTemplateRequest(TypedDict, closed=True):
    job_template_id: "capo_iot.types.job_template_id.JobTemplateId"
    """<p>The unique identifier of the job template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeJobTemplateRequest) -> dict:
    out: dict = {}
    return out
