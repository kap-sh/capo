"""Generated from Smithy shape ``com.amazonaws.emrcontainers#CreateJobTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.date
    import capo_emr_containers.types.job_template_arn
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string


class CreateJobTemplateResponse(TypedDict, closed=True):
    id: NotRequired["capo_emr_containers.types.resource_id_string.ResourceIdString"]
    """<p>This output display the created job template ID.</p>"""
    name: NotRequired[
        "capo_emr_containers.types.resource_name_string.ResourceNameString"
    ]
    """<p>This output displays the name of the created job template.</p>"""
    arn: NotRequired["capo_emr_containers.types.job_template_arn.JobTemplateArn"]
    """<p>This output display the ARN of the created job template.</p>"""
    created_at: NotRequired["capo_emr_containers.types.date.Date"]
    """<p>This output displays the date and time when the job template was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateJobTemplateResponse:
    out: CreateJobTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_emr_containers.types.date

        out["created_at"] = capo_emr_containers.types.date._deserialize_json(
            data["createdAt"]
        )
    return out
