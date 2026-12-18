"""Generated from Smithy shape ``com.amazonaws.entityresolution#GetIdMappingJobInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.entity_name_or_id_mapping_workflow_arn
    import capo_entityresolution.types.job_id


class GetIdMappingJobInput(TypedDict, closed=True):
    workflow_name: "capo_entityresolution.types.entity_name_or_id_mapping_workflow_arn.EntityNameOrIdMappingWorkflowArn"
    """<p>The name of the workflow.</p>"""
    job_id: "capo_entityresolution.types.job_id.JobId"
    """<p>The ID of the job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIdMappingJobInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetIdMappingJobInput:
    out: GetIdMappingJobInput = {}  # type: ignore[typeddict-item]
    if data.get("workflowName") is not None:
        out["workflow_name"] = data["workflowName"]
    else:
        out["workflow_name"] = ""
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    return out
