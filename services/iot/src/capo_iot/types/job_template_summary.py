"""Generated from Smithy shape ``com.amazonaws.iot#JobTemplateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.date_type
    import capo_iot.types.job_description
    import capo_iot.types.job_template_arn
    import capo_iot.types.job_template_id


class JobTemplateSummary(TypedDict, closed=True):
    job_template_arn: NotRequired["capo_iot.types.job_template_arn.JobTemplateArn"]
    """<p>The ARN of the job template.</p>"""
    job_template_id: NotRequired["capo_iot.types.job_template_id.JobTemplateId"]
    """<p>The unique identifier of the job template.</p>"""
    description: NotRequired["capo_iot.types.job_description.JobDescription"]
    """<p>A description of the job template.</p>"""
    created_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The time, in seconds since the epoch, when the job template was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobTemplateSummary:
    out: JobTemplateSummary = {}  # type: ignore[typeddict-item]
    if data.get("jobTemplateArn") is not None:
        out["job_template_arn"] = data["jobTemplateArn"]
    if data.get("jobTemplateId") is not None:
        out["job_template_id"] = data["jobTemplateId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_iot.types.date_type

        out["created_at"] = capo_iot.types.date_type._deserialize_json(
            data["createdAt"]
        )
    return out
