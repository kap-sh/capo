"""Generated from Smithy shape ``com.amazonaws.iot#CreateJobTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_template_arn
    import capo_iot.types.job_template_id


class CreateJobTemplateResponse(TypedDict, closed=True):
    job_template_arn: NotRequired["capo_iot.types.job_template_arn.JobTemplateArn"]
    """<p>The ARN of the job template.</p>"""
    job_template_id: NotRequired["capo_iot.types.job_template_id.JobTemplateId"]
    """<p>The unique identifier of the job template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateJobTemplateResponse:
    out: CreateJobTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobTemplateArn") is not None:
        out["job_template_arn"] = data["jobTemplateArn"]
    if data.get("jobTemplateId") is not None:
        out["job_template_id"] = data["jobTemplateId"]
    return out
