"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProjectSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.project_arn
    import capo_sagemaker.types.project_entity_name
    import capo_sagemaker.types.project_id
    import capo_sagemaker.types.project_status
    import capo_sagemaker.types.project_type
    import capo_sagemaker.types.timestamp


class ProjectSummary(TypedDict, closed=True):
    project_name: NotRequired[
        "capo_sagemaker.types.project_entity_name.ProjectEntityName"
    ]
    """<p>The name of the project.</p>"""
    project_description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>The description of the project.</p>"""
    project_arn: NotRequired["capo_sagemaker.types.project_arn.ProjectArn"]
    """<p>The Amazon Resource Name (ARN) of the project.</p>"""
    project_id: NotRequired["capo_sagemaker.types.project_id.ProjectId"]
    """<p>The ID of the project.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time that the project was created.</p>"""
    project_status: NotRequired["capo_sagemaker.types.project_status.ProjectStatus"]
    """<p>The status of the project.</p>"""
    project_type: NotRequired["capo_sagemaker.types.project_type.ProjectType"]
    """<p>The type of the project.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProjectSummary:
    out: ProjectSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    if data.get("ProjectDescription") is not None:
        out["project_description"] = data["ProjectDescription"]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    if data.get("ProjectId") is not None:
        out["project_id"] = data["ProjectId"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("ProjectStatus") is not None:
        import capo_sagemaker.types.project_status

        out["project_status"] = (
            capo_sagemaker.types.project_status._deserialize_aws_json_1_1(
                data["ProjectStatus"]
            )
        )
    if data.get("ProjectType") is not None:
        import capo_sagemaker.types.project_type

        out["project_type"] = (
            capo_sagemaker.types.project_type._deserialize_aws_json_1_1(
                data["ProjectType"]
            )
        )
    return out
