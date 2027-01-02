"""Generated from Smithy shape ``com.amazonaws.iot#DeleteJobTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_template_id


class DeleteJobTemplateRequest(TypedDict, closed=True):
    job_template_id: "capo_iot.types.job_template_id.JobTemplateId"
    """<p>The unique identifier of the job template to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteJobTemplateRequest) -> dict:
    out: dict = {}
    return out
